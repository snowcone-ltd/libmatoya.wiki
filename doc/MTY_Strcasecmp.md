Case insensitive string comparison.  

For more information, see `strcasecmp` from the C standard library.  

```C  
int32_t MTY_Strcasecmp(
    const char * s0,
    const char * s1
);
```  
## Parameters  
**`s0` (`const char *`)**  

First string to compare.  
###  
**`s1` (`const char *`)**  

Second string to compare.  
###  
## Return value  
**`int32_t`**  

If the strings match, returns 0, otherwise a non-zero value.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: Memory](Memory)  

