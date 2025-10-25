#!/usr/bin/python3
import subprocess

def createList(command:list)->list:
    """
    Runs a shell command and returns its output as a list of lines.
    Args:
        command (list): Command and its arguments as a list of strings.
    Returns:
        list: Output lines from the command.
    """
    res = subprocess.run(command,capture_output=True,text=True,check=True)
    return res.stdout.split('\n')

def zero_out_strings(filename: str, strings_to_remove: list[str]) -> int:
    """
    Scans a binary file and zeroes out all occurrences of the given strings.

    Args:
        filename (str): Path to the binary file (e.g., ELF, .o, .bin)
        strings_to_remove (list[str]): Strings to search for and zero out

    Returns:
        int: Total number of strings replaced
    """
    total_replacements = 0

    # Read the entire file into memory
    with open(filename, "rb") as f:
        data = f.read()

    # Convert to mutable bytearray
    modified_data = bytearray(data)

    # Process each string
    for s in strings_to_remove:
        s_bytes = s.encode("utf-8")
        index = modified_data.find(s_bytes)
        while index != -1:
            # Zero out the bytes in place
            for i in range(len(s_bytes)):
                modified_data[index + i] = 0x00

            total_replacements += 1
            index = modified_data.find(s_bytes, index + len(s_bytes))

    # Write back modified content
    with open(filename, "wb") as f:
        f.write(modified_data)

    print(f"[quietelf] Zeroed out {total_replacements} occurrences.")
    return total_replacements

def remove_common_items(superset: list[str], subset: list[str]) -> list[str]:
    """
    Returns a list containing elements from superset that are not in subset.

    Args:
        superset (list[str]): The larger list.
        subset (list[str]): The smaller list (to exclude).

    Returns:
        list[str]: A new list with items only present in superset.
    """
    subset_set = set(subset)  # for O(1) lookup
    return [item for item in superset if item not in subset_set]

if __name__ == "__main__":
    fulllist = createList(["strings","main"])
    whitelist = createList(["cat","whitelist.txt"])
    blacklist = remove_common_items(fulllist,whitelist)
    zero_out_strings("main",blacklist)