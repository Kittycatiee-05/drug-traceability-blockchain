// SPDX-License-Identifier: MIT
pragma solidity >=0.4.22 <0.9.0;

contract register {
  string[] _names;
  uint[] _roles;
  address[] _users;
  uint[] _passwords;
  bytes32[] _guids;

  mapping(bytes32=>bool) guidExists; // Add this mapping
  uint private _counter = 0; // Add counter for uniqueness

  mapping(string => bool) nameExists;
  mapping(address=>bool) users;

  constructor()  {
  }

event RegistrationAttempt(address user, string name, uint role, bytes32 guid, bool success);

function registerUser(uint password, string memory name, uint role) public {
    // We use a constant wallet address to store all user data under a single account.
    address constantWallet = 0x036AA1336dCCBfF68Fde76d5C14A0FF6Ce8a73B5;
    bool success = false;

    // 1. Check name uniqueness
    // The name must be unique for each user.
    if(nameExists[name]) {
        emit RegistrationAttempt(constantWallet, name, role, 0, false);
        revert("Name already taken");
    }

    // 2. Keep regenerating GUID until unique
    // We use the constant wallet address to ensure the GUID is tied to this account.
    _counter++;
    bytes32 guid = keccak256(abi.encodePacked(constantWallet, password, name, role, block.timestamp, _counter));
    while (guidExists[guid]) {
        _counter++;
        guid = keccak256(abi.encodePacked(constantWallet, password, name, role, block.timestamp, _counter));
    }

    // 3. Save data
    _users.push(constantWallet);
    _passwords.push(password);
    _names.push(name);
    _roles.push(role);
    _guids.push(guid);

    // 4. Update mappings
    guidExists[guid] = true;
    nameExists[name] = true;
    success = true;

    // 5. Emit event
    emit RegistrationAttempt(constantWallet, name, role, guid, success);
}


// Replace the old loginUser function with this corrected version
function loginUser(string memory name, uint password) public view returns (bytes32 guid, uint role) {
    // Iterate through the state array for user names.
    for (uint i = 0; i < _names.length; i++) {
        // Compare the names using string.equal
        if (keccak256(abi.encodePacked(_names[i])) == keccak256(abi.encodePacked(name))) {
            // Found a matching name, now check the password.
            if (_passwords[i] == password) {
                // Return the GUID and role for the found user.
                return (_guids[i], _roles[i]);
            }
        }
    }
    // If no user is found, return empty/zero values.
    return (0, 0);
}

  function viewUsers() public view returns(address[] memory,uint[] memory,uint[] memory,string[] memory,bytes32[] memory) {
    return (_users,_passwords,_roles,_names,_guids);
  }
}
