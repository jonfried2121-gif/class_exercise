class DictUtils:
    liss_value=[]
    liss_key=[]
    tuple_list=[("a",1),("B",2),("c",3),("d",4)]
    dict ={"aaa": 111, "bbbbbb" :333333, "cccc":5555, "ddddd": 77777}
    dictionary =["a","b","c","d"]

    #1
    @staticmethod
    def from_list(keys,value):
        new_dict={}
        for i in range(len(DictUtils.liss_value)):
            new_dict[DictUtils.liss_key[i]] = DictUtils.liss_value[i]
    #2
    @staticmethod
    def from_tuples(tuples_list):
        new_dict={}
        for i in range(len(tuples_list)):
            new_dict[DictUtils.tuple_list[i][0]] = DictUtils.tuple_list[i][1]

    #3
    @staticmethod
    def count_dict(items):
        items={}
        count =0
        for i in range(len(DictUtils.liss_value)):
            if DictUtils.liss_value[i]  not in items:
                items[DictUtils.liss_value[i]]=""
                count += 1
            else:
                continue
            for j in range(len(DictUtils.liss_value)-1):
                if DictUtils.liss_value[j + 1] == items[i]:
                    count += 1
                else:
                    continue
            items[DictUtils.liss_value[i]] = count
            count = 0
    #4
    @staticmethod
    def nested_info(keys, defult_value = None):
        new_dict ={}
        for key in keys:
            new_dict[key] = {defult_value}
        print(new_dict)

    #7
    @staticmethod
    def find_key_by_value(dictonary, value):
        for key in dictonary:
            if dictonary[key] == value:
                return key
        return None

    #8
    @staticmethod
    def dict_status(dictionary):
        empty = True
        full = True
        if len(dictionary) == 0:
            print("the list is empty")
        else:
            for key in dictionary:
                if dictionary[key] != "":
                    empty = False
                if dictionary[key] == "":
                    full = False
            if empty:
                print("the has empty values")
            elif full:
                print("the list is full")
            elif not empty and not full:
                print("the list has some empty values")

     #9
    @staticmethod
    def numeric_stats(dictionary):
        sum = 0
        min = float("inf")
        max = None
        count = 0
        for key in dictionary:
            if isinstance(dictionary[key],int):
                if max == None:
                    max = dictionary[key]
                if dictionary[key] >= max:
                    max = dictionary[key]
                elif dictionary[key] <= min:
                    min =dictionary[key]
                sum += dictionary[key]
                count += 1
        avg = sum / count
        print(f"the sum of numbers in the list is {sum} and the average is {avg} the biggest number is {max} and the smallest number is {min}")
    #9
    @staticmethod
    def common_keys (dict1, dict2):
        common=[]
        for key in dict1:
            if key in dict2:
               common.append(key)
        print(common)

    #10
    @staticmethod
    def print_dict (dictionary, title ="Dictionary"):
        print(f"===my{title}===")
        for key in dictionary:
            print(key,":",dictionary[key])
        print("=============")

    #11
    @staticmethod
    def safe_update(dictionary, key, value):
        if key in dictionary:
            if dictionary[key] == value:
                print("both key and value exist")
            else:
                print("only the key exist")
        else:
            print("both dont exist")

    #12
    @staticmethod
    def merge_dicts (dict1, dict2, conflict_stratagey="keep first"):
        new_dict = {}
        for k, v in dict1.items():
            new_dict[k] =v
        for k, v in dict2.items():
            if k in new_dict:
                if conflict_stratagey == "keep first":
                    continue
                if conflict_stratagey == "sum_valus":
                    new_dict[k] += v
                    continue
            new_dict[k] = v

    #13
    @staticmethod
    def filter_dict(dictionary, filter_func):
        new_dict ={}
        for k, v in dictionary.items():
            if k == filter_func[0] and k== filter_func[1]:
                new_dict[k] = v
        print(new_dict)


    #14
    @staticmethod
    def invert_dict (dictionary):
        new_dict ={}
        for k, v in dictionary.items():
            if v not in new_dict:
                new_dict[v] = k
        print(new_dict)








