import sys
import json

def load_json(path):
    with open(path) as f:
        return json.load(f)

def val_to_dict(values):
    values_dict = {}
    for key in values['values']:
        values_dict[key['id']] = key['value']
        
    return values_dict

def fill_tests(tests, values):
    stack = []
    # добавляем все элементы в стек
    if isinstance(tests, list):
        for test in tests:
            stack.append(test)
    else:
        stack.append(tests)
    
    while stack:
        current = stack.pop()
        
        if isinstance(current, dict):
            # записываем значение в value
            test_id = current['id']
            if test_id in values:
                current['value'] = values[test_id]
            
            # если есть вложенные списки то добавляем в стек
            if 'values' in current:
                inner_val = current['values']
                if isinstance(inner_val, list):
                    for item in inner_val:
                        stack.append(item)
                else:
                    stack.append(inner_val)
            
def make_report(rep_path, tests_data):
    with open(rep_path, 'w') as f:
        json.dump(tests_data, f)

def main():
    values_path = sys.argv[1]
    tests_path = sys.argv[2]
    report_path = sys.argv[3]

    values_json = load_json(values_path)
    tests_json = load_json(tests_path)
    
    values = val_to_dict(values_json)

    fill_tests(tests_json['tests'], values)
    
    make_report(report_path, tests_json)

if __name__ == "__main__":
    main()