"""
Very hard
Write a function that sorts the words in a given string lexicographically (lexical sort) and by length in reverse order.
"""

class ReverseSortLexicalAndLength:
    def reverse_sort(self, given_string) -> str:
        string_to_list = given_string.split()
        result = " ".join(sorted(string_to_list, key=len, reverse=True))

        return result

if __name__ == "__main__":
    reverse_sort_object = ReverseSortLexicalAndLength()
    print(reverse_sort_object.reverse_sort("You've rocked the pragmatic world in the making!"))
    print(reverse_sort_object.reverse_sort("Tesh makes my world worth enjoying and living for."))
    print(reverse_sort_object.reverse_sort("Shaken by the bloody truth and crazy lies."))
    print(reverse_sort_object.reverse_sort("Programming in Python is a lot of fun."))