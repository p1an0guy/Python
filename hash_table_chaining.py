# Jonah Chan
# 03.09.2025

# note: the point of this exercise was to implement
# a hash table class from scratch, so that I would learn more
# about it than if I simply watched a video about hash tables

class HashTable:
  def __init__(self):
    # create the max size and create the array
    self.max_size = 10
    self.arr = [[] for element in range(self.max_size)]
  
  def get_hash(self, key):
    # create the hash function
    hash_num = 0
    for char in key:
      hash_num += ord(char) # convert every character to ascii
    return hash_num % self.max_size
     
  def add(self, key, val):
    # add a key-value pair to the hash table
    hash_num = self.get_hash(key)
    duplicate = False
    
    ## case 1: adding a key that already exists
    for element in self.arr[hash_num]:
      if key == element[0]: # if the key matches an existing key
        element[1] = val    # update the value
        duplicate = True    # then end the loop
        break

    # case 2: if no duplicates, add the key-value pair to the hash table
    if duplicate == False:
      self.arr[hash_num].append([key, val])
    
  def get(self, key):
    # use the key to retrieve the value
    hash_num = self.get_hash(key)
    for element in self.arr[hash_num]:
      if key == element[0]:
        return element[1]
    return None
    
  def remove(self, key):
    # use the key to delete the key-value pair
    hash_num = self.get_hash(key)
    
    for element in self.arr[hash_num]: # get to correct arr in hash arr
      if element[0] == key:
        self.arr[hash_num].remove(element)
  
# test it
hash_table = HashTable()
hash_table.add('one', 1)
print(hash_table.get('one'))
hash_table.add('one', 2)
print(hash_table.get('one'))
hash_table.add('two', 2)
hash_table.remove('one')
print(hash_table.get('one'))