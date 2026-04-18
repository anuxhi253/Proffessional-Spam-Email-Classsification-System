import json

notebook_path = 'spam_detection_xgboost.ipynb'

try:
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    for cell in nb.get('cells', []):
        if cell.get('cell_type') == 'code':
            source = cell.get('source', [])
            new_source = []
            for line in source:
                # Fix !pip to %pip
                if line.strip().startswith('!pip install'):
                    line = line.replace('!pip install', '%pip install')
                new_source.append(line)
            cell['source'] = new_source

    with open(notebook_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
    
    print(f"Successfully fixed {notebook_path}")

except Exception as e:
    print(f"Error fixing notebook: {e}")
