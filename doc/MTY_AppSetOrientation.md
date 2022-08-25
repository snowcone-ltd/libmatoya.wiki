Set the devices orientation.  

The app defaults to [`MTY_ORIENTATION_USER`](MTY_Orientation).  

```C  
void MTY_AppSetOrientation(
    MTY_App *       ctx,
    MTY_Orientation orientation
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`orientation` ([`MTY_Orientation`](MTY_Orientation))**  

Requested orientation.  
###  
## Platform support  
<img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

