db.createCollection("log_sensor", {
   validator: {
      $jsonSchema: {
         bsonType: "object",
         required: ["sensor_id", "suhu", "kelembaban", "timestamp"],
         properties: {
            sensor_id: {
               bsonType: "string",
               description: "ID Sensor harus berupa teks"
            },
            suhu: {
               bsonType: "double",
               description: "Suhu harus berupa angka desimal (float)"
            },
            kelembaban: {
               bsonType: "int",
               minimum: 0,
               maximum: 100,
               description: "Kelembaban harus angka bulat antara 0-100"
            },
            timestamp: {
               bsonType: "date",
               description: "Waktu harus dalam format tanggal"
            }
         }
      }
   }
})