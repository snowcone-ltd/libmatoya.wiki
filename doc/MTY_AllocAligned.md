Allocate zeroed aligned memory.  

For more information, see `_aligned_malloc` on Windows and `posix_memalign` on Unix.  

```C  
void *MTY_AllocAligned(
    size_t size,
    size_t align
);
```  
## Parameters  
**`size` (`size_t`)**  

Size in bytes of the requested buffer.  
###  
**`align` (`size_t`)**  

Alignment required in bytes. This value must be a power of two and at most 1024.  
###  
## Return value  
**`void *`**  

The zeroed and aligned buffer.

 This function can not return `NULL`. It will call `abort()` on failure.

 The returned buffer must be destroyed with [`MTY_FreeAligned`](MTY_FreeAligned).  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Memory](Memory)  

