Get an item from an `MTY_JSON` object.  

```C  
const MTY_JSON *MTY_JSONObjGetItem(
    const MTY_JSON * json,
    const char *     key
);
```  
## Parameters  
**`json` (`const MTY_JSON *`)**  

An `MTY_JSON` object.  
###  
**`key` (`const char *`)**  

Key to lookup.  
###  
## Return value  
**`const MTY_JSON *`**  

If the `key` exists, the associated item is returned. This reference is valid only as long as the `json` item is also valid.

 If the `key` does not exist, `NULL` is returned.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: JSON](JSON)  

