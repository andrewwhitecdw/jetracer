from pathlib import Path

def test_tamiya_bom_tables_have_consistent_columns():
    content = Path('docs/tamiya/bill_of_materials.md').read_text()
    in_table = False
    expected = None
    for lineno, line in enumerate(content.splitlines(), start=1):
        if line.startswith('|'):
            cells = [c.strip() for c in line.split('|')[1:-1]]
            if all(c.replace('-', '').replace(':', '').replace(' ', '') == '' for c in cells):
                continue
            if not in_table:
                expected = len(cells)
                in_table = True
            else:
                assert len(cells) == expected, (
                    f"Row {lineno} has {len(cells)} columns (expected {expected}): {line!r}"
                )
        else:
            in_table = False
