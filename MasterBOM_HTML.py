import adsk.core, adsk.fusion, traceback
import os
import json
import csv
from collections import defaultdict

def run(context):
    ui = None
    try:
        app = adsk.core.Application.get()
        ui = app.userInterface
        design = adsk.fusion.Design.cast(app.activeProduct)
        
        if not design:
            ui.messageBox('No active Fusion design found!', 'Master BOM Error')
            return
        
        root = design.rootComponent
        ui.messageBox('Generating Master BOM with sortable table...', 'Master BOM')
        
        prop_cache = {}
        partnum_cache = {}
        
        hierarchy = defaultdict(lambda: defaultdict(int))
        flat_bom = defaultdict(lambda: {'qty': 0, 'material': 'N/A', 'mass': 0.0, 'level': 0, 'is_leaf': True, 'part_number': ''})
        
        def get_mass(comp, occ):
            key = comp.name
            if key in prop_cache: return prop_cache[key]
            mass = 0.0
            try:
                props = occ.getPhysicalProperties(adsk.fusion.CalculationAccuracy.LowCalculationAccuracy)
                mass = props.mass
            except:
                try:
                    props = comp.getPhysicalProperties(adsk.fusion.CalculationAccuracy.LowCalculationAccuracy)
                    mass = props.mass
                except:
                    pass
            prop_cache[key] = mass
            return mass
        
        def get_part_number(comp):
            key = comp.name
            if key in partnum_cache: return partnum_cache[key]
            pn = comp.partNumber.strip() if hasattr(comp, 'partNumber') and comp.partNumber else ""
            pn = pn if pn else comp.name.strip()
            partnum_cache[key] = pn
            return pn
        
        def traverse(occurrences, parent_name="", level=0):
            for i in range(occurrences.count):
                occ = occurrences.item(i)
                comp = occ.component
                name = comp.name.strip()
                
                part_number = get_part_number(comp)
                material = comp.material.name if comp.material else "N/A"
                mass = get_mass(comp, occ)
                
                key = name
                flat_bom[key]['qty'] += 1
                if flat_bom[key]['material'] == "N/A":
                    flat_bom[key]['material'] = material
                flat_bom[key]['mass'] += mass
                flat_bom[key]['level'] = max(flat_bom[key]['level'], level)
                flat_bom[key]['part_number'] = part_number
                
                if occ.childOccurrences and occ.childOccurrences.count > 0:
                    flat_bom[key]['is_leaf'] = False
                    traverse(occ.childOccurrences, name, level + 1)
                
                hierarchy[parent_name][name] += 1
        
        traverse(root.occurrences)
        
        total_mass = sum(item['mass'] for item in flat_bom.values())
        
        html_data = {
            "hierarchy": {k: dict(v) for k, v in hierarchy.items()},
            "flat_bom": dict(flat_bom),
            "total_mass": total_mass,
            "assembly_name": root.name,
            "max_level": max((item.get('level', 0) for item in flat_bom.values()), default=0)
        }
        
        output_folder = os.path.join(os.path.expanduser("~/Documents"), "MasterBOM_Output")
        os.makedirs(output_folder, exist_ok=True)
        
        base_name = f"MasterBOM_{root.name.replace(' ', '_').replace('/', '_')}"
        
        html_path = os.path.join(output_folder, base_name + ".html")
        csv_path  = os.path.join(output_folder, base_name + ".csv")
        
        html_content = generate_html(html_data)
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        save_csv(csv_path, flat_bom)
        
        ui.messageBox(f'Success!\n\nMaster BOM saved in:\n{output_folder}', 'Master BOM')
        
    except Exception as e:
        if ui:
            ui.messageBox(f'Failed:\n{traceback.format_exc()}', 'Master BOM Error')

def save_csv(csv_path, flat_bom):
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Part Name', 'Quantity', 'Material', 'Level', 'Is Leaf', 'Mass per Unit (kg)', 'Total Mass (kg)'])
        for key in sorted(flat_bom.keys()):
            it = flat_bom[key]
            mpu = it['mass'] / it['qty'] if it['qty'] > 0 else 0
            writer.writerow([key, it['qty'], it['material'], 
                            it.get('level', 0), 'Yes' if it.get('is_leaf', False) else 'No', 
                            round(mpu, 4), round(it['mass'], 4)])

def generate_html(data):
    flat_rows = []
    for idx, k in enumerate(sorted(data["flat_bom"].keys()), start=1):
        it = data["flat_bom"][k]
        mpu = it["mass"] / it["qty"] if it["qty"] > 0 else 0
        leaf_class = ' class="leaf-row"' if it.get("is_leaf", False) else ''
        flat_rows.append(f'<tr{leaf_class}><td>{idx}</td><td>{k}</td><td>{it["qty"]}</td><td>{it["material"]}</td><td>{it.get("level", 0)}</td><td>{"Yes" if it.get("is_leaf", False) else "No"}</td><td>{mpu:.4f}</td><td>{it["mass"]:.4f}</td></tr>')
    
    flat_table_body = "\n".join(flat_rows)
    max_level = data.get("max_level", 0)
    level_checkboxes = "".join([f'<label style="margin-right:12px;"><input type="checkbox" class="level-check" value="{i}" checked onchange="applyFilters()"> Level {i}</label>' for i in range(max_level + 1)])
    
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Master BOM - {data.get('assembly_name', 'Assembly')}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        input, button {{ padding: 8px; margin: 5px 5px 10px 0; }}
        table {{ border-collapse: collapse; width: 100%; margin: 20px 0; }}
        th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
        th {{ background: #f4f4f4; cursor: pointer; }}
        .leaf-row td {{ color: #0066cc; font-weight: bold; }}
        .tree {{ margin: 15px 0; }}
        details {{ margin: 6px 0; }}
        summary {{ cursor: pointer; font-weight: bold; }}
        .total {{ font-weight: bold; color: #0066cc; }}
        
        /* Leaf node styling */
        details.leaf > summary {{
            color: #0066cc;
            font-weight: normal;
            cursor: default;
            padding-left: 30px;
            position: relative;
        }}
        details.leaf > summary::marker,
        details.leaf > summary::-webkit-details-marker {{
            display: none !important;
        }}
        details.leaf > summary:before {{
            content: "• ";
            color: #0066cc;
            position: absolute;
            left: 8px;
            font-size: 18px;
        }}
    </style>
</head>
<body>
    <h1>Master BOM — {data.get('assembly_name', 'Assembly')}</h1>
    
    <h2>Hierarchy Tree</h2>
    <div class="tree" id="tree"></div>
    
    <h2>Flat Part List</h2>
    
    <div style="background:#f9f9f9; padding:12px; border:1px solid #ddd; margin-bottom:15px;">
        <strong>Filter Flat Part List:</strong><br><br>
        <input type="text" id="search" placeholder="Filter by part name..." onkeyup="applyFilters()" style="width:300px;">
        <button onclick="resetSort()" style="margin-left:5px;">Reset to Default</button>
        
        <br><br>
        <strong>Show Levels:</strong><br>
        {level_checkboxes}
        <label style="margin-left:20px;"><input type="checkbox" id="leaf-only" onchange="applyFilters()"> Leaf Nodes Only</label>
    </div>
    
    <table id="flatTable">
        <thead>
            <tr>
                <th>#</th>
                <th>Part Name</th>
                <th>Quantity</th>
                <th>Material</th>
                <th>Level</th>
                <th>Is Leaf</th>
                <th>Mass per Unit (kg)</th>
                <th>Total Mass (kg)</th>
            </tr>
        </thead>
        <tbody>{flat_table_body}</tbody>
    </table>
    
    <p class="total">Total Assembly Mass: {data.get('total_mass', 0):.4f} kg</p>
    
    <script>
        const data = {json.dumps(data, ensure_ascii=False)};
        let currentSort = 'default'; // 'default' or 'partnumber'
        
        function buildTree() {{
            const container = document.getElementById('tree');
            function createNode(parentName) {{
                const children = data.hierarchy[parentName] || {{}};
                if (Object.keys(children).length === 0) return null;
                
                const ul = document.createElement('ul');
                ul.style.listStyle = 'none';
                ul.style.paddingLeft = '25px';
                
                Object.keys(children).sort().forEach(childName => {{
                    const qty = children[childName];
                    const hasChildren = Object.keys(data.hierarchy[childName] || {{}}).length > 0;
                    
                    const li = document.createElement('li');
                    const details = document.createElement('details');
                    details.open = true;
                    if (!hasChildren) details.classList.add('leaf');
                    
                    const summary = document.createElement('summary');
                    summary.textContent = childName + " ×" + qty;
                    details.appendChild(summary);
                    
                    const subNode = createNode(childName);
                    if (subNode) details.appendChild(subNode);
                    
                    li.appendChild(details);
                    ul.appendChild(li);
                }});
                return ul;
            }}
            
            const rootDetails = document.createElement('details');
            rootDetails.open = true;
            const rootSummary = document.createElement('summary');
            rootSummary.textContent = '📁 Root Assembly';
            rootDetails.appendChild(rootSummary);
            
            const rootChildren = createNode('');
            if (rootChildren) rootDetails.appendChild(rootChildren);
            container.appendChild(rootDetails);
        }}
        
        function updateRowNumbers() {{
            const rows = document.querySelectorAll('#flatTable tbody tr');
            let visibleIndex = 1;
            rows.forEach(row => {{
                if (row.style.display === 'none') return;
                row.cells[0].textContent = visibleIndex;
                visibleIndex += 1;
            }});
        }}

        function resetSort() {{
            currentSort = 'default';
            const tbody = document.querySelector('#flatTable tbody');
            const rows = Array.from(tbody.querySelectorAll('tr'));
            
            rows.sort((a, b) => {{
                const nameA = a.cells[1].textContent.trim();
                const nameB = b.cells[1].textContent.trim();
                return nameA.localeCompare(nameB);
            }});
            
            rows.forEach(row => tbody.appendChild(row));
            updateRowNumbers();
        }}
        
        function applyFilters() {{
            const term = document.getElementById('search').value.toLowerCase();
            const showLeafOnly = document.getElementById('leaf-only').checked;
            const checkedLevels = Array.from(document.querySelectorAll('.level-check:checked')).map(cb => parseInt(cb.value));
            
            const rows = document.querySelectorAll('#flatTable tbody tr');
            rows.forEach(row => {{
                const cells = row.cells;
                const partName = cells[1].textContent.toLowerCase();
                const level = parseInt(cells[4].textContent);
                const isLeaf = cells[5].textContent === 'Yes';
                
                const match = partName.includes(term);
                const levelMatch = checkedLevels.includes(level);
                const leafMatch = !showLeafOnly || isLeaf;
                
                row.style.display = (match && levelMatch && leafMatch) ? '' : 'none';
            }});
            updateRowNumbers();
        }}
        
        buildTree();
        
        // Initial sort by Part Name (default)
        resetSort();
    </script>
</body>
</html>"""
    return html