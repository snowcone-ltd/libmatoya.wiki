Stable qsort.  

For more information, see `qsort` from the C standard library. The difference between this function and `qsort` is that the order of elements that compare equally will be preserved.  

```C  
void MTY_Sort(
    void *          buf,
    size_t          len,
    size_t          size,
    MTY_CompareFunc func
);
```  
## Parameters  
**`buf` (`void *`)**  

The buffer to sort.  
###  
**`len` (`size_t`)**  

Number of elements in `buf`.  
###  
**`size` (`size_t`)**  

Size in bytes of each element.  
###  
**`func` ([`MTY_CompareFunc`](MTY_CompareFunc))**  

Function called to compare elements as the algorithm processes the buffer.  
###  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Memory](Memory)  

