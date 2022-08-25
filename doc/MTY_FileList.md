A list of files.  

```C  
typedef struct {
    MTY_FileDesc * files;
    uint32_t       len;
} MTY_FileList;
```  
## Members  
**`files` ([`MTY_FileDesc *`](MTY_FileDesc))**  

List of file descriptions.  
###  
**`len` (`uint32_t`)**  

Number of elements in `files`.  
###  
## See also  
[Module: File](File)  

