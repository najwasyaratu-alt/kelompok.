db.createCollection("log_sensor", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      required: ["suhu", "kelembaban"],
      properties: {
        suhu: { bsonType: "double" },
        kelembaban: { bsonType: "int", minimum: 0, maximum: 100 },
      },
    },
  },
});
