Case insensitive substring search.  

For more information, see `strcasestr` from the C standard library.  

```C  
char *MTY_Strcasestr(
    const char * s0,
    const char * s1
);
```  
## Parameters  
**`s0` (`const char *`)**  

String to be scanned.  
###  
**`s1` (`const char *`)**  

String containing the sequence of characters to match.  
###  
## Return value  
**`char *`**  

A pointer to the first occurrence in `s1` of the entire sequence of characters specified in `s0`, or `NULL` if the sequence is not present in `s0`.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Memory](Memory)  

