
def get_todo(filepath='todo.txt'):
    """ Read a text file and  return the list of to-do-items. """
    with open(filepath,'r') as file:
        todos = file.readlines()
    return todos

def write_todo(todos, filepath='todo.txt'):
    """ Write the to-do items list in the text file"""
    with open(filepath,'w') as file:
        file.writelines(todos)
        
# print(__name__)
# item = get_todo()
# print(item)

if __name__ == '__main__':
    print('Hello')
    item = get_todo()
    print(item)