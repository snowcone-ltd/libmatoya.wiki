Set an item in an `MTY_JSON` object.  

This function will replace an existing key with the same name.  

```C  
bool MTY_JSONObjSetItem(
    MTY_JSON *   json,
    const char * key,
    MTY_JSON *   value
);
```  
## Parameters  
**`json` (`MTY_JSON *`)**  

An `MTY_JSON` object.  
###  
**`key` (`const char *`)**  

Key to set.  
###  
**`value` (`MTY_JSON *`)**  

Value associated with `key`.  
###  
## Return value  
**`bool`**  

Returns `true` if `value` was set successfully, otherwise `false`.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: JSON](JSON)  

