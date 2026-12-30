def accepts(schema):
    if schema.get("required")!=["order_id"]:
        return False
    return schema.get("properties",{}).get("order_id",{}).get("type")=="string"
