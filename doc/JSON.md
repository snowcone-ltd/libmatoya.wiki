JSON parsing and construction.  

### Functions  
| Name | Brief |  
| ---- | ----- |  
| [MTY_JSONParse](MTY_JSONParse) | Parse a string into an `MTY_JSON` item. |  
| [MTY_JSONReadFile](MTY_JSONReadFile) | Parse the contents of a file into an `MTY_JSON` item. |  
| [MTY_JSONDuplicate](MTY_JSONDuplicate) | Deep copy an `MTY_JSON` item. |  
| [MTY_JSONDestroy](MTY_JSONDestroy) | Destroy an `MTY_JSON` item. |  
| [MTY_JSONSerialize](MTY_JSONSerialize) | Serialize an `MTY_JSON` item into a string. |  
| [MTY_JSONWriteFile](MTY_JSONWriteFile) | Serialize an `MTY_JSON` item and write it to a file. |  
| [MTY_JSONGetLength](MTY_JSONGetLength) | Get the number of items in an `MTY_JSON` item. |  
| [MTY_JSONObjCreate](MTY_JSONObjCreate) | Create a new JSON object. |  
| [MTY_JSONArrayCreate](MTY_JSONArrayCreate) | Create a new JSON array. |  
| [MTY_JSONObjKeyExists](MTY_JSONObjKeyExists) | Check if a key exists on a JSON object. |  
| [MTY_JSONObjGetKey](MTY_JSONObjGetKey) | Get a key on a JSON object by its index. |  
| [MTY_JSONObjDeleteItem](MTY_JSONObjDeleteItem) | Delete an item from a JSON object. |  
| [MTY_JSONObjGetItem](MTY_JSONObjGetItem) | Get an item from a JSON object. |  
| [MTY_JSONObjSetItem](MTY_JSONObjSetItem) | Set an item on a JSON object. |  
| [MTY_JSONArrayIndexExists](MTY_JSONArrayIndexExists) | Check if an item exists in a JSON array. |  
| [MTY_JSONArrayDeleteItem](MTY_JSONArrayDeleteItem) | Delete an item from a JSON array. |  
| [MTY_JSONArrayGetItem](MTY_JSONArrayGetItem) | Get an item from a JSON array. |  
| [MTY_JSONArraySetItem](MTY_JSONArraySetItem) | Set an item in a JSON array. |  
| [MTY_JSONArrayAppendItem](MTY_JSONArrayAppendItem) | Append an item to a JSON array. |  
| [MTY_JSONObjGetString](MTY_JSONObjGetString) | Get a string value from a JSON object. |  
| [MTY_JSONObjGetInt](MTY_JSONObjGetInt) | Get an `int32_t` value from a JSON object. |  
| [MTY_JSONObjGetUInt](MTY_JSONObjGetUInt) | Get a `uint32_t` value from a JSON object. |  
| [MTY_JSONObjGetInt8](MTY_JSONObjGetInt8) | Get an `int8_t` value from a JSON object. |  
| [MTY_JSONObjGetUInt8](MTY_JSONObjGetUInt8) | Get a `uint8_t` value from a JSON object. |  
| [MTY_JSONObjGetInt16](MTY_JSONObjGetInt16) | Get a `uint8_t` value from a JSON object. |  
| [MTY_JSONObjGetUInt16](MTY_JSONObjGetUInt16) | Get a `uint16_t` value from a JSON object. |  
| [MTY_JSONObjGetFloat](MTY_JSONObjGetFloat) | Get a `float` value from a JSON object. |  
| [MTY_JSONObjGetBool](MTY_JSONObjGetBool) | Get a `bool` value from a JSON object. |  
| [MTY_JSONObjIsValNull](MTY_JSONObjIsValNull) | Check if a value is `NULL` on a JSON object. |  
| [MTY_JSONObjSetString](MTY_JSONObjSetString) | Set a string value on a JSON object. |  
| [MTY_JSONObjSetInt](MTY_JSONObjSetInt) | Set an `int32_t` value on a JSON object. |  
| [MTY_JSONObjSetUInt](MTY_JSONObjSetUInt) | Set a `uint32_t` value on a JSON object. |  
| [MTY_JSONObjSetFloat](MTY_JSONObjSetFloat) | Set a `float` value on a JSON object. |  
| [MTY_JSONObjSetBool](MTY_JSONObjSetBool) | Set a `bool` value on a JSON object. |  
| [MTY_JSONObjSetNull](MTY_JSONObjSetNull) | Set a `NULL` value on a JSON object. |  
| [MTY_JSONArrayGetString](MTY_JSONArrayGetString) | Get a string value from a JSON array. |  
| [MTY_JSONArrayGetInt](MTY_JSONArrayGetInt) | Get an `int32_t` value from a JSON array. |  
| [MTY_JSONArrayGetUInt](MTY_JSONArrayGetUInt) | Get a `uint32_t` value from a JSON array. |  
| [MTY_JSONArrayGetFloat](MTY_JSONArrayGetFloat) | Get a `float` value from a JSON array. |  
| [MTY_JSONArrayGetBool](MTY_JSONArrayGetBool) | Get a `bool` value from a JSON array. |  
| [MTY_JSONArrayIsValNull](MTY_JSONArrayIsValNull) | Check if a value is `NULL` in a JSON array. |  
| [MTY_JSONArraySetString](MTY_JSONArraySetString) | Set a string value in a JSON array. |  
| [MTY_JSONArraySetInt](MTY_JSONArraySetInt) | Set an `int32_t` value in a JSON array. |  
| [MTY_JSONArraySetUInt](MTY_JSONArraySetUInt) | Set a `uint32_t` value in a JSON array. |  
| [MTY_JSONArraySetFloat](MTY_JSONArraySetFloat) | Set a `float` value in a JSON array. |  
| [MTY_JSONArraySetBool](MTY_JSONArraySetBool) | Set a `bool` value in a JSON array. |  
| [MTY_JSONArraySetNull](MTY_JSONArraySetNull) | Set a `NULL` value in a JSON array. |  
