File drop event.  

```C  
typedef struct {
    const char * name;
    const void * buf;
    size_t       size;
} MTY_DropEvent;
```  
## Members  
**`name` (`const char *`)**  

The name of file.  
###  
**`buf` (`const void *`)**  

A buffer containing the contents of the file.  
###  
**`size` (`size_t`)**  

The size of `data`.  
###  
## See also  
[Module: App](App)  

