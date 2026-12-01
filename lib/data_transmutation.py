def split_by_newline(d):
    return d.split("\n")

def strings_to_nums(d, split_by=''):
    return [int(i) for i in d.split(split_by)]