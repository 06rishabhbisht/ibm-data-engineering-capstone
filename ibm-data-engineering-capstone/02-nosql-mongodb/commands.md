# MongoDB catalog tasks

## Import catalog.json (course-provided file)
```bash
mongoimport --host localhost --port 27017 -u root -p <PASSWORD> \
  --authenticationDatabase admin --db catalog --collection electronics --file catalog.json
```

## Mongo shell
```javascript
use catalog
db.electronics.createIndex({ "type": 1 })

// number of laptops
db.electronics.countDocuments({ "type": "laptop" })

// mobile phones with screen size 6
db.electronics.countDocuments({ "type": "smart phone", "screen size": 6 })

// average screen size of smart phones
db.electronics.aggregate([
  { $match: { "type": "smart phone" } },
  { $group: { _id: "$type", average: { $avg: "$screen size" } } }
])
```

## Export type and screen size of smart phones to CSV
```bash
mongoexport --host localhost --port 27017 -u root -p <PASSWORD> \
  --authenticationDatabase admin --db catalog --collection electronics \
  --query='{"type":"smart phone"}' --fields _id,type,"screen size" \
  --type=csv --out electronics.csv
```
