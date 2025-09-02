from flask import Flask, jsonify, render_template, request, redirect, session
from web3 import Web3, HTTPProvider
import os, json
from collections import defaultdict

MAP_FILE = os.path.join(os.path.dirname(__file__), 'formula_manu_map.json')
ADMIN_WALLET_ADDRESS = '0x07A09db42471Be82B1Bb4e2c9BFFf5392082B849'
def load_map():
    try:
        with open(MAP_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_map(m):
    tmp = MAP_FILE + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(m, f, indent=2, ensure_ascii=False)
    os.replace(tmp, MAP_FILE)

# Map wallet → list of manufacturer names
     
def connect_Blockchain_drug(acc):
    blockchain_address = "http://127.0.0.1:7545"
    web3 = Web3(HTTPProvider(blockchain_address))
    if (acc == 0):
        acc = web3.eth.accounts[0]
    web3.eth.defaultAccount = acc
    artifact_path = '../build/contracts/drug.json'
    contract_address = "0x48b7B91FecDcC725E8119d8242354Cd93aB46678"
    with open(artifact_path) as f:
        contract_json = json.load(f)
        contract_abi = contract_json['abi']

    contract = web3.eth.contract(address=contract_address, abi=contract_abi)
    print('connected with blockchain')
    return (contract, web3)


def connect_Blockchain_register(acc):
    blockchain_address = "http://127.0.0.1:7545"
    web3 = Web3(HTTPProvider(blockchain_address))
    if (acc == 0):
        acc = web3.eth.accounts[0]
    web3.eth.defaultAccount = acc
    artifact_path = '../build/contracts/register.json'
    contract_address = "0x036AA1336dCCBfF68Fde76d5C14A0FF6Ce8a73B5"
    with open(artifact_path) as f:
        contract_json = json.load(f)
        contract_abi = contract_json['abi']

    contract = web3.eth.contract(address=contract_address, abi=contract_abi)
    print('connected with blockchain')
    return (contract, web3)


app = Flask(__name__)
app.secret_key = 'makeskilled'


@app.route('/')
def indexPage():
    print("Home route hit!")
    return render_template('index.html')


@app.route('/register')
def registerPage():
    return render_template('register.html')


@app.route('/login')
def loginPage():
    return render_template('login.html')


# @app.route('/registerUser', methods=['GET', 'POST'])
# def registerUser():
#     name = request.form['name']
#     role = int(request.form['role'])
#     walletaddr = request.form['walletaddr']
#     password = int(request.form['password'])
#     print(walletaddr, password, name, role)
#     contract, web3 = connect_Blockchain_register(walletaddr)
#     account = web3.eth.accounts[0]
#     tx_hash = contract.functions.registerUser(
#         walletaddr, password, name, role).transact({
#     'from': account
# })
#     web3.eth.wait_for_transaction_receipt(tx_hash)
#     return redirect('/login')

# ...existing code...

# @app.route('/registerUser', methods=['GET', 'POST'])
# def registerUser():
#     try:
#         from web3 import Web3
#         import time
#         from eth_abi import encode
#         name = request.form['name']
#         role = int(request.form['role'])
#         walletaddr = request.form['walletaddr']
#         password = int(request.form['password'])
        
#         walletaddr = Web3.to_checksum_address(walletaddr)  # ensure correct format
#         print(walletaddr, password, name, role)
        

#         contract, web3 = connect_Blockchain_register(walletaddr)
#         _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
#         account = web3.eth.accounts[0]
        
#         print("DEBUG - existing names in contract:", _names)
#         print("DEBUG - existing GUIDs:", [g.hex() for g in _guids])
#         print("DEBUG - trying to register:", name)
        
#         # Do a dry-run first
#         contract.functions.registerUser(
#         walletaddr, password, name, role
#         ).call({'from': account})
    
#         # If no revert, then do the real tx
#         tx_hash = contract.functions.registerUser(
#             walletaddr, password, name, role
#         ).transact({'from': account})
#         receipt = web3.eth.wait_for_transaction_receipt(tx_hash)

#         # Parse event logs
#         logs = contract.events.RegistrationAttempt().process_receipt(receipt)
#         if logs and logs[0]['args']['success']:
#             user_guid = logs[0]['args']['guid']
#             print("Registered user GUID:", user_guid.hex())
#             session['username'] = name
#             session['guid'] = user_guid.hex()
#         # redirect based on role...
#         else:
#             print("Registration failed: Event showed success = false")
#             return redirect('/register')
#         # 🔎 Debug: precompute what GUID *should* look like
#         # since you can't read `_counter` directly, simulate with +1
#         counter_test = len(_users) + 1  
#         test_guid = Web3.keccak(encode(
#             ['address', 'uint256', 'string', 'uint256', 'uint256', 'uint256'],
#             [walletaddr, password, name, role, int(time.time()), counter_test]
#         ))
#         print("DEBUG - expected GUID:", test_guid.hex())

#         # 1. Send transaction
#         tx_hash = contract.functions.registerUser(
#             walletaddr, password, name, role
#         ).transact({'from': account})

#         # 2. Wait for confirmation
#         receipt = web3.eth.wait_for_transaction_receipt(tx_hash)

#         # 3. Parse event logs (clean way to get GUID)
#         logs = contract.events.RegistrationAttempt().process_receipt(receipt)
#         if logs and logs[0]['args']['success']:
#             user_guid = logs[0]['args']['guid']
#             print("Registered user GUID:", user_guid)

#             # Save session
#             session['username'] = name
#             session['guid'] = user_guid.hex()  # store as hex string for readability

#             # Role-based redirect
#             if role == 1:
#                 return redirect('/labdashboard')
#             elif role == 2:
#                 return redirect('/manudashboard')
#             elif role == 3:
#                 return redirect('/waremdashboard')
#             elif role == 4:
#                 return redirect('/transdashboard')
#             elif role == 5:
#                 return redirect('/waretdashboard')
#             elif role == 6:
#                 return redirect('/hospitalsdashboard')
#             elif role == 7:
#                 return redirect('/retailersdashboard')
#             elif role == 8:
#                 return redirect('/patientsdashboard')
#             else:
#                 print("Unexpected role:", role, flush=True)
#                 return redirect('/login')
#         else:
#             print("Registration failed: No success event")
#             return redirect('/register')

#     # except Exception as e:
#     #     print("Registration error:", e)
#     #     return redirect('/register')
#     except Exception as e:
#         print("❌ Registration simulation failed:", e)
#         return redirect('/register')

@app.route('/registerUser', methods=['GET', 'POST'])
def registerUser():
    try:
        from web3 import Web3
        import time
        from eth_abi import encode

        name = request.form['name']
        role = int(request.form['role'])
        walletaddr = request.form['walletaddr']
        password = int(request.form['password'])

        walletaddr = Web3.to_checksum_address(walletaddr)  # ensure correct format
        print(walletaddr, password, name, role)

        contract, web3 = connect_Blockchain_register(walletaddr)
        _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
        account = web3.eth.accounts[0]

        print("DEBUG - existing names in contract:", _names)
        print("DEBUG - existing GUIDs:", [g.hex() for g in _guids])
        print("DEBUG - trying to register:", name)

        # 🔍 Manual pre-checks to avoid hitting Solidity revert
        if name in _names:
            print(f"❌ Cannot register: Name '{name}' already exists")
            return redirect('/register')

        # Precompute expected GUID
        counter_test = len(_users) + 1
        test_guid = Web3.keccak(encode(
            ['address', 'uint256', 'string', 'uint256', 'uint256', 'uint256'],
            [walletaddr, password, name, role, int(time.time()), counter_test]
        ))

        if test_guid.hex() in [g.hex() for g in _guids]:
            print(f"⚠️ GUID collision detected for {test_guid.hex()}")
            return redirect('/register')

        print("DEBUG - expected GUID:", test_guid.hex())

        # ✅ Proceed with registration
        tx_hash = contract.functions.registerUser(
            password, name, role
        ).transact({'from': account})

        receipt = web3.eth.wait_for_transaction_receipt(tx_hash)

        # Parse event logs
        logs = contract.events.RegistrationAttempt().process_receipt(receipt)
        if logs and logs[0]['args']['success']:
            user_guid = logs[0]['args']['guid']
            print("Registered user GUID:", user_guid.hex())

            # Save session
            session['username'] = name
            session['guid'] = user_guid.hex()

            # Role-based redirect
            role_routes = {
                1: '/labdashboard',
                2: '/manudashboard',
                3: '/waremdashboard',
                4: '/transdashboard',
                5: '/waretdashboard',
                6: '/hospitalsdashboard',
                7: '/retailersdashboard',
                8: '/patientsdashboard',
            }
            return redirect(role_routes.get(role, '/login'))
        else:
            print("❌ Registration failed: No success event")
            return redirect('/register')

    except Exception as e:
        print("❌ Registration error:", e)
        return redirect('/register')


# @app.route('/loginUser', methods=['GET', 'POST'])
# def loginUser():
#     name = request.form['name']
#     password = int(request.form['password'])
#     walletaddr = request.form['walletaddr']

#     contract, web3 = connect_Blockchain_register(walletaddr)
#     _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

#     userIndex = None
#     for i in range(len(_names)):
#         if _names[i] == name and _passwords[i] == password:
#             userIndex = i
#             break

#     if userIndex is not None:
#         session['username'] = name
#         session['guid'] = _guids[userIndex]
#         session['role'] = _roles[userIndex]
#         role = _roles[userIndex]
#         if role == 1:
#             return redirect('/labdashboard')
#         elif role == 2:
#             return redirect('/manudashboard')
#         elif role == 3:
#             return redirect('/waremdashboard')
#         elif role == 4:
#             return redirect('/transdashboard')
#         elif role == 5:
#             return redirect('/waretdashboard')
#         elif role == 6:
#             return redirect('/hospitalsdashboard')
#         elif role == 7:
#             return redirect('/retailersdashboard')
#         elif role == 8:
#             return redirect('/patientsdashboard')
#         else:
#             print("Unexpected role:", role, flush=True)
#             return redirect('/login')
#     else:
#         print("Login failed")
#         return redirect('/login')

@app.route('/loginUser', methods=['GET', 'POST'])
def loginUser():
    name = request.form['name']
    password = int(request.form['password'])

    # All users use the same admin wallet address for all transactions
    contract, web3 = connect_Blockchain_register(ADMIN_WALLET_ADDRESS)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    userIndex = None
    for i in range(len(_names)):
        # Correctly check for matching name and password
        if _names[i] == name and _passwords[i] == password:
            userIndex = i
            break

    if userIndex is not None:
        session['username'] = name
        # Store the unique user GUID in the session
        session['guid'] = _guids[userIndex].hex()
        session['role'] = _roles[userIndex]
        # All users share the same wallet address for all transactions
        session['walletaddr'] = ADMIN_WALLET_ADDRESS 
        role = _roles[userIndex]
        if role == 1:
            return redirect('/labdashboard')
        elif role == 2:
            return redirect('/manudashboard')
        elif role == 3:
            return redirect('/waremdashboard')
        elif role == 4:
            return redirect('/transdashboard')
        elif role == 5:
            return redirect('/waretdashboard')
        elif role == 6:
            return redirect('/hospitalsdashboard')
        elif role == 7:
            return redirect('/retailersdashboard')
        elif role == 8:
            return redirect('/patientsdashboard')
        else:
            print("Unexpected role:", role, flush=True)
            return redirect('/login')
    else:
        print("Login failed")
        return redirect('/login')


@app.route('/labdashboard')
def labDashboard():
    return render_template('labdashboard.html')


@app.route('/manudashboard')
def manudashboard():
    walletaddr = session['walletaddr']
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
    print("Users", _users)
    print("Names", _names)
    contract, web3 = connect_Blockchain_drug(walletaddr)
    _labGuids,_lab, _labmanu, _labform = contract.functions.viewLabManufacturers().call()
    data = []
    print("lab",_lab)
    for i in range(len(_labform)):
        dummy = []
        if (_labmanu[i] == walletaddr) and _roles[i]==1:
            dummy.append(_labform[i])
            dummy.append(_lab[i])
            labindex = i
            print("labIndex", labindex)
            dummy.append(_names[labindex])
            print(dummy)
        else:
            continue
        data.append(dummy)
        print("Data" , i, " ",data)
    l = len(data)
    return render_template('manudashboard.html', len=l, dashboard_data=data)


@app.route('/waremdashboard')
def waremdashboard():
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    contract, web3 = connect_Blockchain_drug(0)
    _lotmanu, _lotid, _lotpillcount, _lotlabform, _lotstatus = contract.functions.viewLots().call()

    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    _lotmanuwarehousem, _lotwarehousem, _lotidwarehousem = contract.functions.viewLotWareM().call()
    _waremtransport, _transporters, _warettransport, _transportStatus, _lotidtransport = contract.functions.viewTransport().call()
    data = []
    for i in range(len(_lotidwarehousem)):
        if _lotwarehousem[i] == session['walletaddr']:
            dummy = []
            userIndex = _users.index(_lotmanuwarehousem[i])
            dummy.append(_names[userIndex])
            dummy.append(_lotmanuwarehousem[i])
            dummy.append(_lotidwarehousem[i])
            labformIndex = _lotid.index(_lotidwarehousem[i])
            dummy.append(_lotlabform[labformIndex])
            dummy.append(_lotpillcount[labformIndex])

            try:
                lotstatusIndex = _lotidtransport.index(_lotidwarehousem[i])
                if _transportStatus[lotstatusIndex] == 0:
                    dummy.append('In-Transit')
                else:
                    dummy.append('Delivered')
            except:
                dummy.append('Available')

            data.append(dummy)
    l = len(data)
    return render_template('waremdashboard.html', len=l, dashboard_data=data)


@app.route('/logout')
def logout():
    session['walletaddr'] = ''
    return redirect('/')


#LAB
#changed
@app.route('/shareFormula', methods=['POST', 'GET'])
def shareFormula():
    manu_wallet = request.form['walletaddr']
    manu_name = request.form['manu_name']
    mformula = request.form['mformula']

    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    # Find GUIDs for lab and manufacturer
    lab_guid = session.get('guid')
    manu_guid = None
    for i in range(len(_users)):
        if _users[i] == manu_wallet and _names[i] == manu_name and int(_roles[i]) == 2:
            manu_guid = _guids[i]
            break

    if not manu_guid or not lab_guid:
        return "❌ Manufacturer or Lab GUID not found", 400

    contract, web3 = connect_Blockchain_drug(manu_wallet)
    from_account = web3.eth.accounts[0]
    tx_hash = contract.functions.addLabManufacturer(
        lab_guid, manu_guid, manu_name, mformula
    ).transact({'from': from_account})

    web3.eth.wait_for_transaction_receipt(tx_hash)
    return redirect('/viewlabmanufacturers')

#changed
@app.route('/viewlabmanufacturers')
def view_lab_manufacturers():
    reg_contract, _ = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = reg_contract.functions.viewUsers().call()
    guid_to_name = {g: n for g, n in zip(_guids, _names)}

    contract, _ = connect_Blockchain_drug(session['walletaddr'])
    labs, manus, names, forms = contract.functions.viewLabManufacturers().call()

    data = []
    for lab_guid, manu_guid, manu_name, formula in zip(labs, manus, names, forms):
        creator_name = guid_to_name.get(lab_guid, "Unknown")
        manufacturer_name = guid_to_name.get(manu_guid, manu_name)
        data.append({
            "creator_name": creator_name,
            "manufacturer_name": manufacturer_name,
            "formula": formula,
            "creator_guid": lab_guid,
            "manufacturer_guid": manu_guid
        })
    return render_template("viewlabmanufacturers.html", data=data)


@app.route('/viewFeedbackslab')
def viewFeedbackslab():
    # Connect to user registry
    reg_contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = reg_contract.functions.viewUsers().call()
    addr_to_user = {u.lower(): n for u, n in zip(_users, _names)}

    # Connect to drug contract
    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    try:
        drugs, feedbacks, authors = contract.functions.viewLabFeedback().call()

        data = []
        if drugs:   # ✅ some feedback exists
            for i in range(len(feedbacks)):  # per drug
                for j in range(len(feedbacks[i])):  # per feedback
                    entry = {
                                "drug": drugs[i],
                                "feedback": feedbacks[i][j],
                                "username": _names[_users.index(authors[i][j])] if authors[i][j] in _users else "Unknown"
                            }
                    data.append(entry)
        return render_template("viewFeedbackslab.html", feedbacks=data)

        # ✅ Always return something structured
        # return jsonify({
        #     "status": "success",
        #     "feedbacks": data,
        #     "message": "No feedback available" if not data else "Feedback list retrieved"
        # })

    except Exception as e:
        print("DEBUG viewLabFeedback error:", e, flush=True)
        return jsonify({"status": "error", "message": str(e)})
    
#ENDLAB

#MANUFACTURER
@app.route('/createlot')
def createlot():
    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    _lotmanuGuids,_lab, _labmanu, _labform = contract.functions.viewLabManufacturers().call()
    data = []
    for i in range(len(_labform)):
        dummy = []
        if (_labmanu[i] == session['walletaddr']):
            dummy.append(_labform[i])
        data.append(dummy)
    return render_template('createlot.html', len1=len(data), dashboard_data1=data)

#changed
@app.route('/createlotform', methods=['POST', 'GET'])
def createlotform():
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
    lotmanu_wallet = session['walletaddr']
    lotmanu_guid = None
    for i in range(len(_users)):
        if _users[i] == lotmanu_wallet:
            lotmanu_guid = _guids[i]
            break

    lotid = int(request.form['lotid'])
    lotpillcount = int(request.form['lotpillcount'])
    lotlabform = request.form['lotlabform']

    contract, web3 = connect_Blockchain_drug(lotmanu_wallet)
    tx_hash = contract.functions.createLot(
        lotmanu_guid, lotid, lotpillcount, lotlabform
    ).transact({'from': web3.eth.accounts[0]})
    web3.eth.wait_for_transaction_receipt(tx_hash)
    return redirect('/viewlots')

#changed
@app.route('/viewlots')
def viewlots():
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
    guid_to_name = {g: n for g, n in zip(_guids, _names)}

    contract, web3 = connect_Blockchain_drug(0)
    _lotmanu, _lotid, _lotpillcount, _lotlabform, _lotstatus = contract.functions.viewLots().call()
    data = []
    for i in range(len(_lotid)):
        dummy = []
        manu_guid = _lotmanu[i]
        dummy.append(guid_to_name.get(manu_guid, "Unknown"))
        dummy.append(manu_guid)
        dummy.append(_lotid[i])
        dummy.append(_lotpillcount[i])
        dummy.append(_lotlabform[i])
        dummy.append('Available' if _lotstatus[i] == 1 else 'Allocated')
        data.append(dummy)
    l = len(data)
    return render_template('viewlots.html', len=l, dashboard_data=data)


@app.route('/allocatewarehousem')
def allocatewarehousem():
    return render_template('allocatewarehousem.html')

#changed
@app.route('/allocatewarehousemform', methods=['POST', 'GET'])
def allocatewarehousemform():
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
    lotmanu_wallet = session['walletaddr']
    lotmanu_guid = None
    lotwarem_wallet = request.form['lotwarem']
    lotwarem_guid = None
    for i in range(len(_users)):
        if _users[i] == lotmanu_wallet:
            lotmanu_guid = _guids[i]
        if _users[i] == lotwarem_wallet:
            lotwarem_guid = _guids[i]
    lotid = int(request.form['lotid'])

    contract, web3 = connect_Blockchain_drug(lotmanu_wallet)
    tx_hash = contract.functions.allocateLotWareM(
        lotmanu_guid, lotid, lotwarem_guid
    ).transact({'from': web3.eth.accounts[0]})
    web3.eth.wait_for_transaction_receipt(tx_hash)
    return redirect('/viewWarehousem')

#changed
@app.route('/viewWarehousem')
def viewWarehousem():
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
    guid_to_name = {g: n for g, n in zip(_guids, _names)}

    contract, web3 = connect_Blockchain_drug(0)
    _lotmanuwarehousem, _lotwarehousem, _lotidwarehousem = contract.functions.viewLotWareM().call()
    data = []
    for i in range(len(_lotmanuwarehousem)):
        dummy = []
        dummy.append(guid_to_name.get(_lotmanuwarehousem[i], "Unknown Manufacturer"))
        dummy.append(_lotmanuwarehousem[i])
        dummy.append(guid_to_name.get(_lotwarehousem[i], "Unknown Warehouse"))
        dummy.append(_lotwarehousem[i])
        dummy.append(_lotidwarehousem[i])
        data.append(dummy)
    l = len(data)
    return render_template('viewWarehousem.html', len=l, dashboard_data=data)

#ENDMANUFACTURER
@app.route('/scheduleTransport')
def scheduleTransport():
    return render_template('scheduleTransport.html')

#changed
@app.route('/scheduletransportform', methods=['GET', 'POST'])
def scheduletransportform():
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
    walletaddr = session['walletaddr']
    warem_guid = None
    transport_wallet = request.form['lottransporter']
    transport_guid = None
    waret_wallet = request.form['lotwaret']
    waret_guid = None
    for i in range(len(_users)):
        if _users[i] == walletaddr:
            warem_guid = _guids[i]
        if _users[i] == transport_wallet:
            transport_guid = _guids[i]
        if _users[i] == waret_wallet:
            waret_guid = _guids[i]
    lotid = int(request.form['lotid'])

    contract, web3 = connect_Blockchain_drug(walletaddr)
    tx_hash = contract.functions.createTransport(
        warem_guid, transport_guid, waret_guid, lotid
    ).transact({'from': web3.eth.accounts[0]})
    web3.eth.wait_for_transaction_receipt(tx_hash)
    return redirect('/viewSchedules')

#changed
@app.route('/viewSchedules')
def viewSchedules():
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
    guid_to_name = {g: n for g, n in zip(_guids, _names)}

    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    _waremtransport, _transporters, _warettransport, _transportStatus, _lotidtransport = contract.functions.viewTransport().call()
    data = []
    for i in range(len(_lotidtransport)):
        dummy = []
        dummy.append(guid_to_name.get(_waremtransport[i], "Unknown WAREM"))
        dummy.append(_waremtransport[i])
        dummy.append(guid_to_name.get(_transporters[i], "Unknown Transporter"))
        dummy.append(_transporters[i])
        dummy.append(guid_to_name.get(_warettransport[i], "Unknown WARET"))
        dummy.append(_warettransport[i])
        dummy.append(_lotidtransport[i])
        dummy.append("Delivered" if _transportStatus[i] == 1 else "In-transit")
        data.append(dummy)
    l = len(data)
    return render_template('viewSchedules.html', len=l, dashboard_data=data)


@app.route('/transdashboard')
def transdashboard():
    walletaddr = session['walletaddr']
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    contract, web3 = connect_Blockchain_drug(walletaddr)
    _waremtransport, _transporters, _warettransport, _transportStatus, _lotidtransport = contract.functions.viewTransport().call()

    data = []
    for i in range(len(_lotidtransport)):
        if _transporters[i] == walletaddr:
            dummy = []
            userIndex = _users.index(_waremtransport[i])
            dummy.append(_names[userIndex])
            dummy.append(_waremtransport[i])
            userIndex = _users.index(_warettransport[i])
            dummy.append(_names[userIndex])
            dummy.append(_warettransport[i])
            dummy.append(_lotidtransport[i])
            if (_transportStatus[i] == 1):
                dummy.append("Delivered")
            else:
                dummy.append("In-transit")
            data.append(dummy)
    l = len(data)

    return render_template('transdashboard.html', len=l, dashboard_data=data)


@app.route('/updateTransport')
def updateTransport():
    return render_template('updateTransport.html')


@app.route('/updateTransportForm', methods=['GET', 'POST'])
def updateTransportForm():
    lotid = int(request.form['lotid'])
    transportStatus = int(request.form['transportStatus'])
    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    tx_hash = contract.functions.updateTransport(
        lotid, transportStatus).transact(
            {
    'from': web3.eth.accounts[0]
}
        )
    web3.eth.wait_for_transaction_receipt(tx_hash)
    return (redirect('/transdashboard'))


# @app.route('/waretdashboard')
# def waretdashboard():
#     walletaddr = session['walletaddr']
#     contract, web3 = connect_Blockchain_register(0)
#     _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

#     contract, web3 = connect_Blockchain_drug(walletaddr)
#     _lotmanu, _lotid, _lotpillcount, _lotlabform, _lotstatus = contract.functions.viewLots().call()

#     contract, web3 = connect_Blockchain_drug(walletaddr)
#     _waremtransport, _transporters, _warettransport, _transportStatus, _lotidtransport = contract.functions.viewTransport().call()

#     data = []
#     for i in range(len(_warettransport)):
#         if _warettransport[i] == walletaddr:
#             dummy = []
#             waremIndex = _users.index(_waremtransport[i])
#             dummy.append(_names[waremIndex])
#             manuIndex = _lotid.index(_lotidtransport[i])
#             manuwallet = _lotmanu[manuIndex]
#             manuIndex = _users.index(manuwallet)
#             dummy.append(_names[manuIndex])
#             # dummy.append(_waremtransport[i])
#             transportIndex = _users.index(_transporters[i])
#             dummy.append(_names[transportIndex])
#             # dummy.append(_transporters[i])
#             lotIndex = _lotid.index(_lotidtransport[i])
#             dummy.append(_lotidtransport[i])
#             dummy.append(_lotlabform[lotIndex])
#             dummy.append(_lotpillcount[lotIndex])
#             if (_transportStatus[i] == 0):
#                 dummy.append('In-Transit')
#             else:
#                 dummy.append('Available')

#             data.append(dummy)
#     l = len(data)
#     return render_template('waretdashboard.html', len=l, dashboard_data=data)

@app.route('/waretdashboard')
def waretdashboard():
    walletaddr = session['walletaddr']
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    contract, web3 = connect_Blockchain_drug(walletaddr)
    _lotmanu, _lotid, _lotpillcount, _lotlabform, _lotstatus = contract.functions.viewLots().call()

    contract, web3 = connect_Blockchain_drug(walletaddr)
    _waremtransport, _transporters, _warettransport, _transportStatus, _lotidtransport = contract.functions.viewTransport().call()

    # Convert all IDs to string for consistent comparison
    _lotid_str = list(map(str, _lotid))
    _lotidtransport_str = list(map(str, _lotidtransport))

    data = []
    for i in range(len(_warettransport)):
        if _warettransport[i] == walletaddr:
            dummy = []

            # WAREM (warehouse manufacturer)
            if _waremtransport[i] in _users:
                waremIndex = _users.index(_waremtransport[i])
                dummy.append(_names[waremIndex])
            else:
                dummy.append("Unknown WAREM")

            # Lot match
            if str(_lotidtransport[i]) in _lotid_str:
                lotIndex = _lotid_str.index(str(_lotidtransport[i]))
                
                # Manufacturer wallet from lot
                manuwallet = _lotmanu[lotIndex]
                if manuwallet in _users:
                    manuIndex = _users.index(manuwallet)
                    dummy.append(_names[manuIndex])
                else:
                    dummy.append("Unknown Manufacturer")

                # Transporter
                if _transporters[i] in _users:
                    transportIndex = _users.index(_transporters[i])
                    dummy.append(_names[transportIndex])
                else:
                    dummy.append("Unknown Transporter")

                # Lot details
                dummy.append(_lotidtransport[i])
                dummy.append(_lotlabform[lotIndex])
                dummy.append(_lotpillcount[lotIndex])
            else:
                print(f"Lot ID {_lotidtransport[i]} not found in {_lotid}", flush=True)
                continue  # skip this record

            # Transport status
            if (_transportStatus[i] == 0):
                dummy.append('In-Transit')
            else:
                dummy.append('Available')

            data.append(dummy)

    return render_template('waretdashboard.html', len=len(data), dashboard_data=data)


@app.route('/distributeHospitals')
def distributeHospitals():
    walletaddr = session['walletaddr']
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    contract, web3 = connect_Blockchain_drug(walletaddr)
    _lotmanu, _lotid, _lotpillcount, _lotlabform, _lotstatus = contract.functions.viewLots().call()

    contract, web3 = connect_Blockchain_drug(walletaddr)
    _waremtransport, _transporters, _warettransport, _transportStatus, _lotidtransport = contract.functions.viewTransport().call()

    # data = []
    # for i in range(len(_warettransport)):
    #     if _warettransport[i] == walletaddr:
    #         dummy = []
    #         lotIndex = _lotid.index(_lotidtransport[i])
    #         dummy.append(_lotlabform[lotIndex])
    #         data.append(dummy)
            
    # Convert IDs to string for consistency (prevents "2" vs 2 mismatch)
    _lotid_str = list(map(str, _lotid))
    _lotidtransport_str = list(map(str, _lotidtransport))

    data = []
    for i in range(len(_warettransport)):
        if _warettransport[i] == walletaddr:
            lot_id = str(_lotidtransport_str[i])

            if lot_id in _lotid_str:  # ✅ Safe check
                lotIndex = _lotid_str.index(lot_id)
                dummy = []
                dummy.append(_lotlabform[lotIndex])
                data.append(dummy)
            else:
                print(f"[WARN] Lot ID {lot_id} in transport not found in lots table", flush=True)

    l = len(data)
    return render_template('distributeHospitals.html', len1=l, dashboard_data1=data)


# changed
@app.route('/distributeHospitalsForm', methods=['GET', 'POST'])
def distributeHospitalsForm():
    drug = request.form['lotlabform']
    hospital_wallet = request.form['hospitalid']
    count = int(request.form['lotpillcount'])

    # Get GUIDs
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
    giver_guid = None
    hospital_guid = None
    for i in range(len(_users)):
        if _users[i] == session['walletaddr']:
            giver_guid = _guids[i]
        if _users[i] == hospital_wallet:
            hospital_guid = _guids[i]

    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    tx_hash = contract.functions.distributeHospital(
        giver_guid, hospital_guid, drug, count
    ).transact({'from': web3.eth.accounts[0]})
    web3.eth.wait_for_transaction_receipt(tx_hash)
    return redirect('/viewDistribution')


@app.route('/distributeRetailers')
def distributeRetailers():
    walletaddr = session['walletaddr']
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    contract, web3 = connect_Blockchain_drug(walletaddr)
    _lotmanu, _lotid, _lotpillcount, _lotlabform, _lotstatus = contract.functions.viewLots().call()

    contract, web3 = connect_Blockchain_drug(walletaddr)
    _waremtransport, _transporters, _warettransport, _transportStatus, _lotidtransport = contract.functions.viewTransport().call()

    # data = []
    # for i in range(len(_warettransport)):
    #     if _warettransport[i] == walletaddr:
    #         dummy = []
    #         lotIndex = _lotid.index(_lotidtransport[i])
    #         dummy.append(_lotlabform[lotIndex])
    #         data.append(dummy)
    
    # Convert IDs to string for safe comparison
    _lotid_str = list(map(str, _lotid))
    _lotidtransport_str = list(map(str, _lotidtransport))

    data = []
    for i in range(len(_warettransport)):
        if _warettransport[i] == walletaddr:
            lot_id = str(_lotidtransport_str[i])

            if lot_id in _lotid_str:  # ✅ Check existence
                lotIndex = _lotid_str.index(lot_id)
                dummy = []
                dummy.append(_lotlabform[lotIndex])
                data.append(dummy)
            else:
                print(f"[WARN] Lot ID {lot_id} (transport) not found in lots", flush=True)

    l = len(data)
    return render_template('distributeRetailers.html', len1=l, dashboard_data1=data)


# changed
@app.route('/distributeRetailersForm', methods=['POST', 'GET'])
def distributeRetailersForm():
    drug = request.form['lotlabform']
    retailer_wallet = request.form['retailerid']
    count = int(request.form['lotpillcount'])

    # Get GUIDs
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
    giver_guid = None
    retailer_guid = None
    for i in range(len(_users)):
        if _users[i] == session['walletaddr']:
            giver_guid = _guids[i]
        if _users[i] == retailer_wallet:
            retailer_guid = _guids[i]

    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    tx_hash = contract.functions.distributeRetailers(
        giver_guid, retailer_guid, drug, count
    ).transact({'from': web3.eth.accounts[0]})
    web3.eth.wait_for_transaction_receipt(tx_hash)
    return redirect('/viewDistribution')

@app.route('/viewDistribution')
def viewDistribution():
    walletaddr = session['walletaddr']
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    contract, web3 = connect_Blockchain_drug(walletaddr)
    _retailwaret, _retailers, _retailerlotlabform, _retailercount = contract.functions.viewRetailers().call()
    _hospitalwaret, _hospitals, _hospitallotlabform, _hospitalcount = contract.functions.viewHospitals().call()
    _lotmanu, _lotid, _lotpillcount, _lotlabform, _lotstatus = contract.functions.viewLots().call()
    data = []
    for i in range(len(_retailwaret)):
        if _retailwaret[i] == walletaddr:
            dummy = []
            retailerIndex = _users.index(_retailers[i])
            dummy.append(_names[retailerIndex])
            dummy.append(_retailerlotlabform[i])
            dummy.append(_retailercount[i])
            data.append(dummy)
    for i in range(len(_hospitalwaret)):
        if _hospitalwaret[i] == walletaddr:
            dummy = []
            hospitalIndex = _users.index(_hospitals[i])
            dummy.append(_names[hospitalIndex])
            dummy.append(_hospitallotlabform[i])
            dummy.append(_hospitalcount[i])
            data.append(dummy)
    l = len(data)
    print(data)
    return render_template('viewDistribution.html', len=l, dashboard_data=data)


@app.route('/hospitalsdashboard')
def hospitalsdashboard():
    walletaddr = session['walletaddr']
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    contract, web3 = connect_Blockchain_drug(walletaddr)
    _hospitalwaret, _hospitals, _hospitallotlabform, _hospitalcount = contract.functions.viewHospitals().call()
    _lotmanu, _lotid, _lotpillcount, _lotlabform, _lotstatus = contract.functions.viewLots().call()
    _labGuids,_lab, _labmanu, _labform = contract.functions.viewLabManufacturers().call()

    data = []
    for i in range(len(_hospitalwaret)):
        if _hospitals[i] == walletaddr:
            dummy = []
            distIndex = _users.index(_hospitalwaret[i])
            dummy.append(_names[distIndex])
            manuIndex = _lotlabform.index(_hospitallotlabform[i])
            lotmanu = _lotmanu[manuIndex]
            manuIndex = _users.index(lotmanu)
            dummy.append(_names[manuIndex])
            labIndex = _labform.index(_hospitallotlabform[i])
            manulab = _lab[labIndex]
            labIndex = _users.index(manulab)
            dummy.append(_names[labIndex])
            dummy.append(_hospitallotlabform[i])
            dummy.append(_hospitalcount[i])
            data.append(dummy)
    l = len(data)
    return render_template('hospitalsdashboard.html', len=l, dashboard_data=data)


@app.route('/givetoPatient')
def givetoPatient():
    walletaddr = session['walletaddr']
    contract, web3 = connect_Blockchain_drug(walletaddr)
    _hospitalwaret, _hospitals, _hospitallotlabform, _hospitalcount = contract.functions.viewHospitals().call()
    data = []
    for i in range(len(_hospitalcount)):
        if walletaddr == _hospitals[i]:
            dummy = []
            dummy.append(_hospitallotlabform[i])
            data.append(dummy)
    l = len(data)

    return render_template('givetoPatient.html', len1=l, dashboard_data1=data)


# changed
@app.route('/givetoPatientForm', methods=['GET', 'POST'])
def givetoPatientForm():
    drug = request.form['lotlabform']
    patient_wallet = request.form['patientId']
    count = int(request.form['lotpillcount'])

    # Get GUIDs
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
    giver_guid = None
    patient_guid = None
    for i in range(len(_users)):
        if _users[i] == session['walletaddr']:
            giver_guid = _guids[i]
        if _users[i] == patient_wallet:
            patient_guid = _guids[i]

    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    tx_hash = contract.functions.givetoPatients(
        giver_guid, patient_guid, drug, count
    ).transact({'from': web3.eth.accounts[0]})
    web3.eth.wait_for_transaction_receipt(tx_hash)
    return redirect('/viewPatients')

@app.route('/viewPatients')
def viewPatients():

    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    _givers, _patients, _giverslotlabform, _giverscount = contract.functions.viewPatients().call()

    data = []
    for i in range(len(_patients)):
        if _givers[i] == session['walletaddr']:
            dummy = []
            patientIndex = _users.index(_patients[i])
            dummy.append(_names[patientIndex])
            dummy.append(_patients[i])
            dummy.append(_giverslotlabform[i])
            dummy.append(_giverscount[i])
            data.append(dummy)
    l = len(data)
    return render_template('viewPatients.html', len=l, dashboard_data=data)


@app.route('/retailersdashboard')
def retailersdashboard():
    walletaddr = session['walletaddr']
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    contract, web3 = connect_Blockchain_drug(walletaddr)
    _retailwaret, _retailers, _retailerlotlabform, _retailercount = contract.functions.viewRetailers().call()
    _lotmanu, _lotid, _lotpillcount, _lotlabform, _lotstatus = contract.functions.viewLots().call()
    _labGuids,_lab, _labmanu, _labform = contract.functions.viewLabManufacturers().call()

    data = []
    for i in range(len(_retailwaret)):
        if _retailers[i] == walletaddr:
            dummy = []
            distIndex = _users.index(_retailwaret[i])
            dummy.append(_names[distIndex])
            manuIndex = _lotlabform.index(_retailerlotlabform[i])
            lotmanu = _lotmanu[manuIndex]
            manuIndex = _users.index(lotmanu)
            dummy.append(_names[manuIndex])
            labIndex = _labform.index(_retailerlotlabform[i])
            manulab = _lab[labIndex]
            labIndex = _users.index(manulab)
            dummy.append(_names[labIndex])
            dummy.append(_retailerlotlabform[i])
            dummy.append(_retailercount[i])
            data.append(dummy)
    l = len(data)
    return render_template('retailersdashboard.html', len=l, dashboard_data=data)


@app.route('/rgivetoPatient')
def rgivetoPatient():
    walletaddr = session['walletaddr']
    contract, web3 = connect_Blockchain_drug(walletaddr)
    _retailwaret, _retailers, _retailerlotlabform, _retailercount = contract.functions.viewRetailers().call()
    data = []
    for i in range(len(_retailercount)):
        if walletaddr == _retailers[i]:
            dummy = []
            dummy.append(_retailerlotlabform[i])
            data.append(dummy)
    l = len(data)
    return render_template('rgivetoPatient.html', len1=l, dashboard_data1=data)


# changed
@app.route('/rgivetoPatientForm', methods=['GET', 'POST'])
def rgivetoPatientForm():
    drug = request.form['lotlabform']
    patient_wallet = request.form['patientId']
    count = int(request.form['lotpillcount'])

    # Get GUIDs
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
    giver_guid = None
    patient_guid = None
    for i in range(len(_users)):
        if _users[i] == session['walletaddr']:
            giver_guid = _guids[i]
        if _users[i] == patient_wallet:
            patient_guid = _guids[i]

    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    tx_hash = contract.functions.givetoPatients(
        giver_guid, patient_guid, drug, count
    ).transact({'from': web3.eth.accounts[0]})
    web3.eth.wait_for_transaction_receipt(tx_hash)
    return redirect('/rviewPatients')

@app.route('/rviewPatients')
def rviewPatients():

    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    _givers, _patients, _giverslotlabform, _giverscount = contract.functions.viewPatients().call()

    data = []
    for i in range(len(_patients)):
        if _givers[i] == session['walletaddr']:
            dummy = []
            patientIndex = _users.index(_patients[i])
            dummy.append(_names[patientIndex])
            dummy.append(_patients[i])
            dummy.append(_giverslotlabform[i])
            dummy.append(_giverscount[i])
            data.append(dummy)
    l = len(data)
    return render_template('rviewPatients.html', len=l, dashboard_data=data)


@app.route('/patientsdashboard')
def patientsdashboard():
    walletaddr = session['walletaddr']
    contract, web3 = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    _givers, _patients, _giverslotlabform, _giverscount = contract.functions.viewPatients().call()
    _labGuids,_lab, _labmanu, _labform = contract.functions.viewLabManufacturers().call()

    data = []
    for i in range(len(_patients)):
        if _patients[i] == walletaddr:
            dummy = []
            giverIndex = _users.index(_givers[i])
            dummy.append(_names[giverIndex])
            labformIndex = _labform.index(_giverslotlabform[i])
            manuIndex = _users.index(_labmanu[labformIndex])
            labIndex = _users.index(_lab[labformIndex])
            dummy.append(_names[manuIndex])
            dummy.append(_names[labIndex])
            dummy.append(_giverslotlabform[i])
            dummy.append(_giverscount[i])
            data.append(dummy)
    l = len(data)
    return render_template('patientsdashboard.html', len=l, dashboard_data=data)


@app.route('/giveFeedback')
def giveFeedback():
    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    _givers, _patients, _giverslotlabform, _giverscount = contract.functions.viewPatients().call()
    data = []
    for i in range(len(_patients)):
        if _patients[i] == session['walletaddr']:
            dummy = []
            dummy.append(_giverslotlabform[i])
            if dummy not in data:
                data.append(dummy)
    l = len(data)
    return render_template('giveFeedback.html', len1=l, dashboard_data1=data)


# changed
@app.route('/giveFeedbackForm', methods=['POST', 'GET'])
def giveFeedbackForm():
    drug = request.form['lotlabform']
    feedback = request.form['feedback']

    contract, web3 = connect_Blockchain_drug(session['walletaddr'])
    _lab, _labmanu, _labform = contract.functions.viewLabManufacturers().call()
    formindex = _labform.index(drug)

    # Get author GUID
    contract_reg, _ = connect_Blockchain_register(0)
    _users, _passwords, _roles, _names, _guids = contract_reg.functions.viewUsers().call()
    author_guid = None
    for i in range(len(_users)):
        if _users[i] == session['walletaddr']:
            author_guid = _guids[i]
            break

    tx_hash = contract.functions.addLabFeedback(formindex, feedback, author_guid).transact(
        {'from': web3.eth.accounts[0]}
    )
    web3.eth.wait_for_transaction_receipt(tx_hash)
    return redirect('/giveFeedback')

@app.route('/export-users')
def exportUserData():
    """
    Exports all user data from the old contract to a JSON file.
    This should be run only once before redeploying.
    """
    try:
        # Connect to the old contract (make sure REGISTER_CONTRACT_ADDRESS is set to the old address)
        contract, _ = connect_Blockchain_register(ADMIN_WALLET_ADDRESS)
        _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()
        
        users_to_export = []
        for i in range(len(_guids)):
            user_data = {
                "guid": _guids[i].hex(),
                "password": _passwords[i],
                "role": _roles[i],
                "name": _names[i],
                "address": _users[i]
            }
            users_to_export.append(user_data)
        
        with open('exported_users.json', 'w') as f:
            json.dump(users_to_export, f, indent=4)
            
        return "User data exported successfully to exported_users.json!"

    except Exception as e:
        return f"Error exporting user data: {e}"

@app.route('/import-users')
def importUserData():
    """
    Imports all user data from a JSON file to the new contract.
    This should be run only once after redeploying.
    """
    try:
        # Connect to the new contract (make sure REGISTER_CONTRACT_ADDRESS is updated)
        contract, web3 = connect_Blockchain_register(ADMIN_WALLET_ADDRESS)
        
        with open('exported_users.json', 'r') as f:
            users_to_import = json.load(f)
            
        for user in users_to_import:
            # You will need a special function in Solidity to accept the GUID for import.
            # Example: contract.functions.privateRegisterUser(
            #    Web3.to_bytes(hexstr=user['guid']),
            #    user['password'],
            #    user['name'],
            #    user['role']
            # ).transact({'from': ADMIN_WALLET_ADDRESS})
            
            # For now, we'll use the regular registerUser function, which will
            # generate a new GUID. This is not ideal for full data integrity.
            tx_hash = contract.functions.registerUser(
                user['password'],
                user['name'],
                user['role']
            ).transact({'from': ADMIN_WALLET_ADDRESS})
            web3.eth.wait_for_transaction_receipt(tx_hash)
            
        return "User data imported successfully to the new contract!"
        
    except FileNotFoundError:
        return "Error: 'exported_users.json' file not found. Please export data first."
    except Exception as e:
        return f"Error importing user data: {e}"

@app.route('/view-imported-users')
def viewImportedUsers():
    """
    Temporary route to verify that user data was successfully imported.
    Prints all user details from the new contract to the console.
    """
    try:
        # Connect to the new contract using the register contract address
        contract, web3 = connect_Blockchain_register(ADMIN_WALLET_ADDRESS)
        _users, _passwords, _roles, _names, _guids = contract.functions.viewUsers().call()

        if len(_guids) > 0:
            print("\n--- Imported User Data ---")
            for i in range(len(_guids)):
                print(f"User {i+1}:")
                print(f"  - GUID: {_guids[i].hex()}")
                print(f"  - Password: {_passwords[i]}")
                print(f"  - Role: {_roles[i]}")
                print(f"  - Name: {_names[i]}")
                print(f"  - Address: {_users[i]}")
            print("--------------------------\n")
            return "User data printed to console. Check your terminal for details."
        else:
            return "No users found in the new contract. The import may have failed."

    except Exception as e:
        return f"Error viewing user data: {e}"


if (__name__ == "__main__"):
    app.run(debug=True,port=5000)
