import os

def transform_files_with_tender(files):
    transformed_files = []
    for file in files or []:
        parts = file["key"].split("/")
        if len(parts) < 3:
            continue
        tender_id = parts[2] if len(parts) > 2 else None
        filename = os.path.basename(file["key"])
        document_id = os.path.splitext(filename)[0]
        transformed_files.append({
            "tender_id": tender_id,
            "name": filename,
            "document_id": document_id,
            "url": file["url"],
            "size": file["size"],
            "last_modified": file["last_modified"]
        })
    return transformed_files
