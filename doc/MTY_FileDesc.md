File properties.  

```C  
typedef struct {
    char * path;
    char * name;
    bool   dir;
} MTY_FileDesc;
```  
## Members  
**`path` (`char *`)**  

The base path to the file.  
###  
**`name` (`char *`)**  

The file name.  
###  
**`dir` (`bool`)**  

The file is a directory.  
###  
## See also  
[Module: File](File)  

