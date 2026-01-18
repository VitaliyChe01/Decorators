import os
from datetime import datetime


def logger(path):
    def __logger(old_function):
        def new_function(*args, **kwargs):
            result = old_function(*args, **kwargs)

            log_entry = f"{datetime.now()}\n"
            log_entry += f"Функция: {old_function.__name__}\n"
            log_entry += f"Аргументы: args={args}, kwargs={kwargs}\n"
            log_entry += f"Результат: {result}\n"
            log_entry += "=" * 50 + "\n"

            with open(path, 'a', encoding='utf-8') as log_file:
                log_file.write(log_entry)

            return result

        return new_function

    return __logger


@logger('flat_iterator_hard.log')
class FlatIteratorHard:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list

    def __iter__(self):
        self.iters_stack = [iter(self.list_of_list)]
        return self

    @logger('flat_iterator_hard.log')
    def __next__(self):
        while self.iters_stack:
            try:
                next_item = next(self.iters_stack[-1])
            except StopIteration:
                self.iters_stack.pop()
                continue

            if isinstance(next_item, list):
                self.iters_stack.append(iter(next_item))
            else:
                return next_item
        raise StopIteration


@logger('test_task_3.log')
def test_task_3():
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIteratorHard(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIteratorHard(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    return "Task 3 tests passed"


if __name__ == '__main__':
    for log_file in ['flat_iterator_hard.log', 'test_task_3.log']:
        if os.path.exists(log_file):
            os.remove(log_file)

    result = test_task_3()
    print(result)

    print("\nЛог-файлы созданы:")
    for log_file in ['flat_iterator_hard.log', 'test_task_3.log']:
        if os.path.exists(log_file):
            print(f"  • {log_file}")