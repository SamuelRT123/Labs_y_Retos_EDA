def new_list():
    array_list = {
        "elements":[],
        "size": 0
    }
    return array_list

def is_empty(my_list):
    return my_list["size"] == 0


def size(my_list):
    return my_list["size"]

def add_first(my_list, element):
    my_list["elements"].insert(0, element)
    my_list["size"] += 1
    return my_list

def add_last(my_list, element):
    my_list["elements"].append(element)
    my_list["size"] += 1
    return my_list

def first_element(my_list):
    if is_empty(my_list):
        print("IndexError: list index out of range")
        return None
    return my_list["elements"][0]

def last_element(my_list):
    if is_empty(my_list):
        print("IndexError: list index out of range")
        return None
    return my_list["elements"][-1]

def get_element(my_list, pos):
    if 0 <= pos < size(my_list):
        return my_list["elements"][pos]
    print("IndexError: list index out of range")
    return None

def delete_element(my_list, pos):
    if 0 <= pos < size(my_list):
        my_list["elements"].pop(pos)
        my_list["size"] -= 1
        return my_list
    return "IndexError: list index out of range"

def remove_first(my_list):
    if is_empty(my_list):
        return "IndexError: list index out of range"
    removed = my_list["elements"].pop(0)
    my_list["size"] -= 1
    return removed

def remove_last(my_list):
    if is_empty(my_list):
        return "IndexError: list index out of range"
    removed = my_list["elements"].pop(-1)
    my_list["size"] -= 1
    return removed

def insert_element(my_list, pos, element):
    if 0 <= pos <= size(my_list):
        my_list["elements"].insert(pos, element)
        my_list["size"] += 1
        return my_list
    print("IndexError: list index out of range")
    return None

def default_function(element_1,element_2):
    if element_1 < element_2:
        return -1
    elif element_1 > element_2:
        return 1
    else:
        return 0

def is_present(my_list, element, compare_function=default_function):
    for i in range(size(my_list)):
        if compare_function(get_element(my_list,i),element) == 0:
            return 1
    return 0

def change_info(my_list, pos, new_info):
    if 0 <= pos < size(my_list):
        my_list["elements"][pos] = new_info
        return my_list
    print("IndexError: list index out of range")
    return None

def exchange(my_list, pos_1, pos_2):
    if 0 <= pos_1 < size(my_list) and 0 <= pos_2 < size(my_list):
        my_list["elements"][pos_1], my_list["elements"][pos_2] = my_list["elements"][pos_2], my_list["elements"][pos_1]
        return my_list
    print("IndexError: list index out of range")
    return None

def sub_list(my_list,pos,elements):
    if 0 <= pos < size(my_list) and pos + elements <= size(my_list):
        sublist = new_list()
        for i in range(pos, pos + elements):
            add_last(sublist, get_element(my_list, i))
        return sublist
    print("IndexError: list index out of range")
    return None

def adjacents(my_list, element):
    if not is_present(my_list, element):
        print("ValueError: element not found in the list")
        return None
    for i in range(size(my_list)):
        if get_element(my_list, i) == element:
            if i > 0 and i < size(my_list) - 1:
                return (get_element(my_list, i - 1), get_element(my_list, i + 1))
            elif i == 0:
                return (get_element(my_list, i + 1))
            else:
                return (get_element(my_list, i - 1))


def to_py_list(my_list):
    return my_list["elements"]
