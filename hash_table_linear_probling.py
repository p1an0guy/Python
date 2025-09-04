# 03.09.2025
# this is my unguided attempt at implementing a hash table
# with linear probing to handle hash collisions

class HashTable:
  def __init__(self):
    self.MAX = 10
    self.deleted = object()
    self.arr = [None for i in range(self.MAX)]
    # with linear probing, we don't need to declare self.arr as
    # an array of arrays, because we won't need to store multiple
    # key-value pairs, unlike with chaining
    
  def gen_hash(self, key): # hash function
    hash_num = 0
    for char in key:
      hash_num += ord(char) # convert key into ascii
    return hash_num % self.MAX
  
  def add(self, key, value):
    val = self.gen_hash(key)
    
    # probe linearly until we find an empty slot
    counter = 0
    while self.arr[val] != self.deleted and self.arr[val] != None and self.arr[val][0] != key:
      val = (val + 1) % self.MAX # keep looping through the hash table
      counter += 1
      if counter == self.MAX:       # if we've made a complete loop without finding space
        print("Hash table is full") # then let the user know there is no more space
        return
    # once we've found the empty slot, insert the key-value pair
    self.arr[val] = [key, value]
    return
    
  def get(self, key):
    val = self.gen_hash(key)
    counter = 0
    
    # otherwise, search until we find a matching key
    while self.arr[val] != None and counter < self.MAX:
      if self.arr[val] != self.deleted and self.arr[val][0] == key:
        return self.arr[val][1]
      val = (val + 1) % self.MAX
      counter += 1
    return
  
  def remove(self, key):
    val = self.gen_hash(key)
  
    # search until we find the proper key
    counter = 0
    while self.arr[val] != None and counter < self.MAX:
      if self.arr[val] != self.deleted and self.arr[val][0] == key:
        self.arr[val] = self.deleted
        return
      # if the user tries to delete something that doesn't exist, return none
      val = (val + 1) % self.MAX
      counter += 1
    return
  
# test it
ht = HashTable()
ht.add("ab", 1)
ht.add("ac", 2)
ht.remove("ab")
print(ht.get("ac"))