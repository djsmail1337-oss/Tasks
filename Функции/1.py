from datetime import datetime
def filter_by_date(records, target_date):
    '''
    Отфильтруйте список словарей, оставив только записи с определенной датой
    :param records: список словарей [{'date': '2023-12-25', 'event': 'Christmas'}]
    :param target_date: 'дата для фильтрации'2023-12-25'
    :return:
        словарь или None
    '''
    result = None
    for dict in records:
        if dict['date'] == target_date:
            result = dict

        print(result)

list = [
    {'date': '2025-11-04', 'event': 'День народного единства'},
    {'date': '2025-12-12', 'event': 'День конституции'},
    {'date': '2025-12-31', 'event': 'Новый год'}
]
if __name__ == "__main__":
    filter_by_date(list, '2025-11-04')