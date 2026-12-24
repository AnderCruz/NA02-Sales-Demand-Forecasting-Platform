"""Bounded single-sheet synthetic OOXML subset. No file, URL or external input interface."""
import re
from datetime import date, timedelta
from decimal import Decimal
from io import BytesIO
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile, ZipInfo

from controls import check

MAIN = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
TYPES = "http://schemas.openxmlformats.org/package/2006/content-types"
SHEET = "xl/worksheets/sheet1.xml"
HEAD = ("InvoiceNo", "StockCode", "Description", "Quantity", "InvoiceDate",
        "UnitPrice", "CustomerID", "Country")
START = date(2011, 1, 3)
BASE = date(1899, 12, 30)
MAX_XML = 128 * 1024 * 1024
MAX_ZIP = 48 * 1024 * 1024


EPOCHS = {0: BASE, 1: date(1904, 1, 1)}
LABELS = ("Mock item", "Café & chá", "Produto Ω", "盆栽")
SST = "xl/sharedStrings.xml"


def parts(epoch=0, strings_table=HEAD, sheet_name="Mock"):
    types = (f'<Types xmlns="{TYPES}"><Default Extension="rels" '
             'ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
             '<Default Extension="xml" ContentType="application/xml"/>')
    for path, kind in (("workbook.xml", "sheet.main"), ("worksheets/sheet1.xml", "worksheet"),
                       ("sharedStrings.xml", "sharedStrings")):
        types += (f'<Override PartName="/xl/{path}" ContentType="application/'
                  f'vnd.openxmlformats-officedocument.spreadsheetml.{kind}+xml"/>')

    def rels(items):
        body = "".join(f'<Relationship Id="rId{i}" Type="{REL}/{kind}" Target="{path}"/>'
                       for i, (kind, path) in enumerate(items, 1))
        return f'<Relationships xmlns="{PKG}">{body}</Relationships>'

    strings = "".join(f"<si><t>{escape(name)}</t></si>" for name in strings_table)
    return {
        "[Content_Types].xml": types + "</Types>",
        "_rels/.rels": rels([("officeDocument", "xl/workbook.xml")]),
        "xl/workbook.xml": (f'<workbook xmlns="{MAIN}" xmlns:r="{REL}">'
                            f'<workbookPr date1904="{epoch}"/><sheets><sheet name="{sheet_name}" '
                            'sheetId="1" r:id="rId1"/></sheets></workbook>'),
        "xl/_rels/workbook.xml.rels": rels([("worksheet", "worksheets/sheet1.xml"),
                                            ("sharedStrings", "sharedStrings.xml")]),
        "xl/sharedStrings.xml": f'<sst xmlns="{MAIN}">{strings}</sst>',
    }


def row(i, values, positions):
    cells = []
    for letter, val in zip("ABCDEFGH", values, strict=True):
        if val is None:
            continue
        if i == 1:
            cell = f't="s"><v>{val}</v>'
        elif isinstance(val, str) and val in positions:
            cell = f't="s"><v>{positions[val]}</v>'
        elif isinstance(val, str):
            cell = f't="inlineStr"><is><t>{escape(val)}</t></is>'
        else:
            cell = f't="n"><v>{val}</v>'
        cells.append(f'<c r="{letter}{i}" {cell}</c>')
    return f'<row r="{i}">{"".join(cells)}</row>'.encode()


def invented(lines, change=None, extra=None, prefix=b"", *, epoch=0, shared=(),
             compression=ZIP_DEFLATED, sheet_name="Mock"):
    """Only the test generator supplies values. No UI or file picker."""
    data = BytesIO()
    with ZipFile(data, "w") as z:
        def info(name):
            entry = ZipInfo(name, (2000, 1, 1, 0, 0, 0))
            entry.compress_type = compression
            return entry

        values = HEAD + tuple(shared)
        positions = {v: i for i, v in enumerate(values)}
        fixed = parts(epoch, values, sheet_name)
        if extra:
            fixed.update(extra)
        for path, body in fixed.items():
            z.writestr(info(path), body.encode())
        with z.open(info(SHEET), "w") as sheet:
            sheet.write(prefix + f'<worksheet xmlns="{MAIN}"><sheetData>'.encode())
            sheet.write(row(1, range(8), positions))
            for i, record in enumerate(lines, 2):
                raw = row(i, record, positions)
                sheet.write(change(raw) if change else raw)
            sheet.write(b"</sheetData></worksheet>")
    return data.getvalue()


def decode(element, number, strings, epoch):
    check(element.attrib == {"r": str(number)}, "row sequence")
    if not len(element):
        return None
    result = {}
    last = ""
    for c in element:
        check(set(c.attrib) == {"r", "t"} and len(c) == 1, "cell structure")
        ref, kind = c.get("r"), c.get("t")
        check(ref and ref[0] in "ABCDEFGH" and ref[1:] == str(number) and ref[0] > last,
              "cell order")
        last = ref[0]
        if kind == "inlineStr":
            check(c[0].tag == "is" and len(c[0]) == 1 and c[0][0].tag == "t", "inline")
            value = c[0][0].text
        else:
            check(kind in ("n", "s") and c[0].tag == "v", "type")
            value = c[0].text
        check(value and len(value) <= 128, "cell length")
        if kind == "s":
            check(re.fullmatch(r"[0-9]{1,5}", value) and int(value) < len(strings), "shared index")
            value = strings[int(value)]
        if number == 1:
            check(kind == "s" and value == HEAD[ord(last) - 65], "header")
        elif last in "AB":
            check(kind in ("s", "inlineStr") and re.fullmatch(r"[0-9A-Za-z-]{1,32}", value), "ID")
            result[last] = value
        elif last in "DEF":
            check(kind == "n" and re.fullmatch(r"-?[0-9]{1,8}(?:[.][0-9]{1,6})?", value),
                  "numeric")
            result[last] = Decimal(value)
        elif last == "C":
            check(kind in ("s", "inlineStr") and value in LABELS, "merchandise")
        # Customer, country and free text do not leave the parser.
    if number == 1:
        check(len(element) == 8, "header length")
        return None
    check(len(result) == 5 and any(c.get("r") == f"C{number}" for c in element), "missing cell")
    quantity, stamp = result["D"], result["E"]
    check(quantity == int(quantity), "quantity")
    check((0 if epoch else 61) <= stamp < 100000, "date system")
    day = (EPOCHS[epoch] + timedelta(days=int(stamp)) - START).days + 1
    if result["A"].lower().startswith("c"):
        status = "cancel"
    elif quantity <= 0 or result["F"] <= 0:
        status = "adjustment"
    else:
        status = "invoiced_units"
    return day, result["B"], int(quantity), status


def shared_text(raw):
    check(b"<!" not in raw and b"<?" not in raw and b"\x00" not in raw, "shared declarations")
    node = ET.fromstring(raw.decode("utf-8"))
    check(node.tag == f"{{{MAIN}}}sst" and not node.attrib and 8 <= len(node) <= 4096, "sst")
    strings = []
    for si in node:
        check(si.tag == f"{{{MAIN}}}si" and not si.attrib and len(si) == 1, "string type")
        t = si[0]
        check(t.tag == f"{{{MAIN}}}t" and not t.attrib and not len(t), "rich string")
        check(t.text and len(t.text) <= 128, "string length")
        strings.append(t.text)
    check(tuple(strings[:8]) == HEAD, "bad shared header")
    return strings


def _rows(blob, limit):
    """Read only the exact invented envelope. Incrementally detach each completed row."""
    check(type(blob) is bytes and 0 < len(blob) <= MAX_ZIP, "compressed bound")
    fixed = parts()
    with ZipFile(BytesIO(blob)) as z:
        entries = z.infolist()
        check(len(entries) == len(fixed) + 1 and set(z.namelist()) == set(fixed) | {SHEET},
              "package inventory")
        check(all(e.compress_type in (ZIP_STORED, ZIP_DEFLATED) and not e.flag_bits & 1 for e in entries),
              "unsupported encoding")
        check(0 < limit <= MAX_XML and sum(e.file_size for e in entries) <= limit, "expanded bound")
        check(z.getinfo(SST).file_size <= 512 * 1024, "string bound")
        strings = shared_text(z.read(SST))
        del fixed[SST]
        book = "xl/workbook.xml"
        check(z.getinfo(book).file_size <= 1024, "workbook length")
        variants = {parts(k, HEAD, name)[book].encode(): k
                    for k in EPOCHS for name in ("Mock", "Sheet1")}
        epoch = variants.get(z.read(book))
        check(epoch is not None, "workbook profile")
        del fixed[book]
        for path, content in fixed.items():
            check(z.getinfo(path).file_size == len(content) and z.read(path) == content.encode(),
                  "unknown package profile")
        parser = ET.XMLPullParser(events=("start", "end"))
        stack = []
        children = {None: ("worksheet",), "worksheet": ("sheetData",), "sheetData": ("row",),
                    "row": ("c",), "c": ("is", "v"), "is": ("t",)}
        total = count = sheets = 0
        tail = b""
        with z.open(SHEET) as source:
            while chunk := source.read(32768):
                total += len(chunk)
                check(total <= limit and b"\x00" not in chunk, "input")
                block = tail + chunk
                check(b"<!" not in block and b"<?" not in block, "unsupported declaration")
                tail = block[-1:]
                parser.feed(chunk)
                for event, elem in parser.read_events():
                    if event == "start":
                        check(elem.tag.startswith("{" + MAIN + "}"), "namespace")
                        elem.tag = elem.tag.split("}", 1)[1]
                        parent = stack[-1].tag if stack else None
                        check(elem.tag in children.get(parent, ()), "unsupported feature")
                        if elem.tag == "sheetData":
                            sheets += 1
                            check(sheets == 1, "sheet")
                        if elem.tag not in ("row", "c"):
                            check(not elem.attrib, "unsupported attributes")
                        stack.append(elem)
                    else:
                        stack.pop()
                        if elem.tag == "row":
                            count += 1
                            check(count <= 550001, "row bound")
                            item = decode(elem, count, strings, epoch)
                            check(count != 1 or len(elem) == 8, "header")
                            stack[-1].remove(elem)
                            elem.clear()
                            if item is not None:
                                yield item
        parser.close()
        check(count >= 2 and not stack and total == z.getinfo(SHEET).file_size, "truncated")


def scan(blob, limit=MAX_XML):
    """Validate all immutable bytes before exposing any projected observations."""
    for _ in _rows(blob, limit):
        pass
    yield from _rows(blob, limit)
