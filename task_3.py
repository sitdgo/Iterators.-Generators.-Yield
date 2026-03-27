class FlatIterator:

    def __init__(self, list_of_list):
        # Вызываем вспомогательную рекурсивную функцию для "выпрямления" списка
        self.flat_list = self._flatten(list_of_list)

    def _flatten(self, nested_list):
        """Вспомогательный метод для рекурсивного раскрытия списков"""
        result = []
        for item in nested_list:
            # Если элемент - это список, запускаем рекурсию
            if isinstance(item, list):
                result.extend(self._flatten(item))
            else:
                result.append(item)
        return result

    def __iter__(self):
        # Курсор для нашего уже плоского списка
        self.cursor = 0
        return self

    def __next__(self):
        if self.cursor >= len(self.flat_list):
            raise StopIteration

        item = self.flat_list[self.cursor]
        self.cursor += 1
        return item


def test_3():
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']


if __name__ == '__main__':
    test_3()
    print("Тест 3 пройден успешно!")
