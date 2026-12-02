def truthy_text(value):
    return str(value).strip().lower() in {'1', 'true', 'yes', 'on'}
