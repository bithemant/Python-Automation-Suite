import csv
import json

if __name__ == '__main__':
    try:
        with open('input.json', 'r') as f:
            data = json.loads(f.read())

        # Columns come from the objects themselves, in the order their
        # keys first appear, so rows are not limited to fixed key names.
        fieldnames = []
        for obj in data:
            for key in obj:
                if key not in fieldnames:
                    fieldnames.append(key)

        with open('output.csv', 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
    except Exception as ex:
        print(f'Error: {str(ex)}')
