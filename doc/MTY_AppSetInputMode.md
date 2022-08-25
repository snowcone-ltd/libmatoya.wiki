Set the app's current mobile input mode.  

The app defaults to [`MTY_INPUT_MODE_UNSPECIFIED`](MTY_InputMode).  

```C  
void MTY_AppSetInputMode(
    MTY_App *     ctx,
    MTY_InputMode mode
);
```  
## Parameters  
**`ctx` (`MTY_App *`)**  

The `MTY_App`.  
###  
**`mode` ([`MTY_InputMode`](MTY_InputMode))**  

Mobile touch input mode.  
###  
## Platform support  
<img alt="Android" src="https://user-images.githubusercontent.com/328897/112064358-34ca4500-8b39-11eb-8459-bd827e13a100.png" />&nbsp;&nbsp;  
## See also  
[Module: App](App)  

