class Dynamic_Array:
    def __init__(self,size,array):
        self.size = size; 
        self.array = array; 

    def _resize(self):
        self.size += 2;
        
    def append(self,element):
        index = 0;
        for item in range(self.array[self.size]):
            index += 1;
            if(item == None):
               self.array.insert(element,item[index])
            return element + "" + item[index]; 


    
    
    


        
