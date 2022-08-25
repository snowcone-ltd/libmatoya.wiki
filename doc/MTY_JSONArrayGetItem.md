Get an item from an `MTY_JSON` array.  

```C  
const MTY_JSON *MTY_JSONArrayGetItem(
    const MTY_JSON * json,
    uint32_t         index
);
```  
## Parameters  
**`json` (`const MTY_JSON *`)**  

An `MTY_JSON` array.  
###  
**`index` (`uint32_t`)**  

Index to lookup.  
###  
## Return value  
**`const MTY_JSON *`**  

If the `index` exists, the item at that index is returned. This reference is valid only as long as the `json` item is also valid.

 If the `index` does not exist, `NULL` is returned.  
## Platform support  
<img alt="Windows" src="https://user-images.githubusercontent.com/328897/112064361-3562db80-8b39-11eb-8fe9-df54341ea976.png" />&nbsp;&nbsp; <img alt="macOS" src="https://user-images.githubusercontent.com/328897/112064362-3562db80-8b39-11eb-859a-69bf5ad3f704.png" />&nbsp;&nbsp; <img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp; <img alt="Linux" src="https://user-images.githubusercontent.com/328897/112064357-34ca4500-8b39-11eb-93d6-20221f3b1bdf.png" />&nbsp;&nbsp; <img alt="Web" src="https://user-images.githubusercontent.com/328897/112064359-34ca4500-8b39-11eb-93f8-575813e10b01.png" />&nbsp;&nbsp;  
## See also  
[Module: JSON](JSON)  

