# JSON
import json 
'''
JavaScript Object Notation (JSON)
 is a lightweight data-interchange format 
 that is easy for humans to read and write, 
 and easy for machines to parse and generate. 
 It is commonly used for transmitting data
 in web applications between a server and a client.


 string: 
 "The String"
 values:
 123
 0.123
 true
 false
 null

 
    array:
    [1, 2, 3, 4]
    object:
    {
    "fieldName: "field value",
    "fieldName2": "field value 2"
    }


  j_str = {
  "x": 123,
  "y": 1.23,
  "b1": true,
   "b2": false,
    "n": null,
    "o": {
    "f1": "value",
    }

  }  
'''




j_str = {
  "x": 123,
  "y": 1.23,
  "b1": True,
  "b2": False,
  "n": None,
  "o": {
     "f1": "value"
    }
}

def main():
  j_json = json.dumps(j_str)
  j = json.loads(j_json)
  print(type(j), j)

  for k in j:
    print(f"{k}: {j[k]} ({type(j[k])})")

  j_str2 = json.dumps(j) 
  print(j_str2) 
  print(json.dumps(j, ensure_ascii=False, indent=5))

  #   json.dump(j, ensure_ascii=False, indent=5, fp=open("j.json", 'w', encoding='utf-8'))
  # j = json.load(open("j.json", "r", encoding='utf-8'))
  # print(j)

  try:
    j = json.load(open("j.json", "r", encoding="utf-8"))
  except json.decoder.JSONDecodeError as err:
    print("Decode error:", err)
  else:
    print(j)


if __name__ == "__main__":
    main()