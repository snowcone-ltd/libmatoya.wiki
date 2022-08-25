Resize previously allocated memory.  

For more information, see `realloc` from the C standard library.  

```C  
void *MTY_Realloc(
    void * mem,
    size_t len,
    size_t size
);
```  
## Parameters  
**`mem` (`void *`)**  

Previously allocated buffer.  
###  
**`len` (`size_t`)**  

Total number of elements in the new buffer.  
###  
**`size` (`size_t`)**  

Size of each element.  
###  
## Return value  
**`void *`**  

The resized buffer. The additional portion of the buffer is not zeroed.

 This function can not return `NULL`. It will call `abort()` on failure.

 The returned buffer must be destroyed with [`MTY_Free`](MTY_Free).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Memory](Memory)  

