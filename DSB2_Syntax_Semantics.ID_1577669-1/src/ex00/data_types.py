def data_types():

    int_type = 1
    str_type = "1"
    float_type = 1.1
    bool_type = True
    list_type = [1, 2, 3]
    dict_type = {"one": 1, "two": 2, "three": 3}
    tuple_type = (1, 2, 3)
    set_type = {1, 2, 3}

    types = [type(int_type).__name__, type(str_type).__name__,
        type(float_type).__name__, type(bool_type).__name__,
        type(list_type).__name__, type(dict_type).__name__,
        type(tuple_type).__name__, type(set_type).__name__,]

    print(f"[{', '.join(types)}]")

if __name__ == '__main__':
    data_types()