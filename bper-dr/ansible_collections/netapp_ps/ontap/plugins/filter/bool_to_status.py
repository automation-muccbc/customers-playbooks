from ansible.errors import AnsibleFilterError

def bool_to_status(value):
    if isinstance(value, str):
        value = value.lower()
        if value in ["true", "yes", "1", "up"]:
            return "up"
        elif value in ["false", "no", "0", "down"]:
            return "down"
        else:
            raise AnsibleFilterError(f"Invalid string boolean value: {value}")
    elif isinstance(value, bool):
        return "up" if value else "down"
    elif isinstance(value, int):
        if value == 1:
            return "up"
        elif value == 0:
            return "down"
        else:
            raise AnsibleFilterError(f"Invalid integer boolean value: {value}")
    else:
        raise AnsibleFilterError(f"Invalid type for boolean conversion: {type(value)}")

class FilterModule(object):
    def filters(self):
        return {
            'bool_to_status': bool_to_status
        }