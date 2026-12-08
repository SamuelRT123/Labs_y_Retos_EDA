# from DataStructures.List import list_node as node
import list_node as node

def new_list():
    single_linked_list = {
        "size": 0,
        "first": None,
        "last": None
    }
    return single_linked_list

def is_empty(my_list):
    return my_list["size"] == 0

def size(my_list):
    return my_list["size"]

def add_first(my_list, element):
    new_node = node.new_single_node(element)
    new_node["next"] = my_list["first"]
    my_list["first"] = new_node
    if my_list["last"] is None:
        my_list["last"] = new_node
    my_list["size"] += 1
    return my_list

def add_last(my_list, element):
    new_node = node.new_single_node(element)
    
    if my_list["last"] is not None:
        my_list["last"]["next"] = new_node
    my_list["last"] = new_node
    if my_list["first"] is None:
        my_list["first"] = new_node
    my_list["size"] += 1
    return my_list


def first_element(my_list):

    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    return node.get_element(my_list["first"])

def last_element(my_list):
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    return node.get_element(my_list["last"])

def get_element(my_list,pos):
    if pos < 0 or pos >= size(my_list):
        raise Exception('IndexError: list index out of range')

    element= my_list["first"]

    for i in range(pos):
        element = node.get_next(element)
    
    return node.get_element(element)

def remove_first(my_list):
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    
    removed = my_list["first"]
    my_list["first"] = node.get_next(removed)
    if my_list["first"] is None:
        my_list["last"] = None
    my_list["size"] -= 1
    return node.get_element(removed)

def remove_last(my_list):
    if is_empty(my_list):
        raise Exception('IndexError: list index out of range')
    
    if size(my_list) == 1:
        removed = my_list["first"]
        my_list["first"] = None
        my_list["last"] = None
        my_list["size"] -= 1
        return node.get_element(removed)

    current = my_list["first"]
    while node.get_next(current) != my_list["last"]:
        current = node.get_next(current)

    removed = my_list["last"]
    current["next"] = None
    my_list["last"] = current
    my_list["size"] -= 1
    return node.get_element(removed)

def delete_element(my_list, pos):
    if pos < 0 or pos >= size(my_list):
        raise IndexError('list index out of range')

    if pos == 0:
        my_list["first"] = node.get_next(my_list["first"])
        if my_list["first"] is None:
            my_list["last"] = None
        my_list["size"] -= 1
        return my_list

    previous = my_list["first"]
    for _ in range(pos - 1):
        previous = node.get_next(previous)

    to_delete = node.get_next(previous)
    previous["next"] = node.get_next(to_delete)

    if to_delete is my_list["last"]:
        my_list["last"] = previous

    my_list["size"] -= 1
    return my_list


def sub_list(my_list, pos, length):
    if pos < 0 or pos + length > size(my_list):
        raise IndexError('list index out of range')

    sublist = new_list()
    current = my_list["first"]

    for i in range(pos):
        current = node.get_next(current)

    for i in range(length):
        add_last(sublist, node.get_element(current))
        current = node.get_next(current)

    return sublist

def to_py_list(my_list):
    py_list = []
    current = my_list["first"]
    while current is not None:
        py_list.append(node.get_element(current))
        current = node.get_next(current)
    return py_list