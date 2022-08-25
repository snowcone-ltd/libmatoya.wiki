Get a symbol from a shared object.  

```C  
void *MTY_SOGetSymbol(
    MTY_SO *     so,
    const char * name
);
```  
## Parameters  
**`so` (`MTY_SO *`)**  

An `MTY_SO`.  
###  
**`name` (`const char *`)**  

The name of the symbol, i.e. `malloc`.  
###  
## Return value  
**`void *`**  

A pointer to the symbol retrieved from the shared object, or `NULL` if the symbol was not found. This symbol is only valid as long as the `MTY_SO` is loaded.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp;  
## See also  
[Module: System](System)  

