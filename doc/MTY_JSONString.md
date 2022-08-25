Get the string value from an `MTY_JSON` string.  

```C  
bool MTY_JSONString(
    const MTY_JSON * json,
    char *           value,
    size_t           size
);
```  
## Parameters  
**`json` (`const MTY_JSON *`)**  

An `MTY_JSON` string.  
###  
**`value` (`char *`)**  

Filled with the string value from `json`.  
###  
**`size` (`size_t`)**  

Size in bytes of `value`.  
###  
## Return value  
**`bool`**  

Returns `true` on success, `false` if the type of `json` is not [`MTY_JSON_STRING`](MTY_JSONType) or the string value from `json` could not fit in `value`.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: JSON](JSON)  

