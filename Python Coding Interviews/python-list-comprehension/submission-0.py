from typing import List


def create_list_of_odds(n: int) -> List[int]:
    n_list = [n for n in range(1, n + 1)]
    n_list = [n for n in n_list if n % 2 == 1]
    return n_list


# do not modify below this line
print(create_list_of_odds(1))
print(create_list_of_odds(5))
print(create_list_of_odds(6))
print(create_list_of_odds(10))
