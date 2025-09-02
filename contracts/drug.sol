//SPDX-License-Identifier: MIT
pragma solidity >=0.4.22 <0.9.0;

contract drug {
  bytes32[] _labGuids;
  bytes32[] _labmanuGuids;
  string[] _labform;
  string[][] _labfeeds;
  bytes32[][] _labfeedAuthors; // Changed from address to bytes32 (GUID)

  bytes32[] _lotwarehousemGuids;
  uint[] _lotidwarehousem;
  bytes32[] _lotmanuwarehousemGuids;

  bytes32[] _lotmanuGuids;
  uint[] _lotid;
  uint[] _lotpillcount;
  string[] _lotlabform;
  uint[] _lotstatus;

  bytes32[] _waremtransportGuids;
  bytes32[] _transportersGuids;
  bytes32[] _warettransportGuids;
  uint[] _lotidtransport;
  uint[] _transportStatus;

  bytes32[] _hospitalwaretGuids;
  bytes32[] _hospitalsGuids;
  string[] _hospitallotlabform;
  uint[] _hospitalcount; 

  bytes32[] _retailwaretGuids;
  bytes32[] _retailersGuids;
  string[] _retailerlotlabform;
  uint[] _retailercount; 

  bytes32[] _giversGuids;
  bytes32[] _patientsGuids;
  string[] _giverslotlabform;
  uint[] _giverscount;

  struct Manufacturer {
    bytes32 guid;
    string[] formulas;
  }

  mapping(bytes32 => Manufacturer) private manufacturers;
  bytes32[] private manufacturerList;
  string[] private _labmanuNames;

  mapping(string=>bool) labmanus;

  function givetoPatients(bytes32 giverGuid, bytes32 patientGuid, string memory lotlabform,uint count) public {
    _giversGuids.push(giverGuid);
    _patientsGuids.push(patientGuid);
    _giverslotlabform.push(lotlabform);
    _giverscount.push(count);
  }

  function viewPatients() public view returns (bytes32[] memory, bytes32[] memory, string[] memory, uint[] memory) {
    return (_giversGuids,_patientsGuids,_giverslotlabform,_giverscount);
  }

  function distributeRetailers(bytes32 waretGuid, bytes32 retailerGuid, string memory lotlabform, uint count) public {
    _retailwaretGuids.push(waretGuid);
    _retailersGuids.push(retailerGuid);
    _retailerlotlabform.push(lotlabform);
    _retailercount.push(count);
  }

  function viewRetailers() public view returns(bytes32[] memory, bytes32[] memory, string[] memory, uint[] memory) {
    return (_retailwaretGuids,_retailersGuids,_retailerlotlabform,_retailercount);
  }

  function distributeHospital(bytes32 waretGuid, bytes32 hospitalGuid, string memory lotlabform, uint count) public {
    _hospitalwaretGuids.push(waretGuid);
    _hospitalsGuids.push(hospitalGuid);
    _hospitallotlabform.push(lotlabform);
    _hospitalcount.push(count);
  }

  function viewHospitals() public view returns(bytes32[] memory, bytes32[] memory, string[] memory, uint[] memory) {
    return (_hospitalwaretGuids,_hospitalsGuids,_hospitallotlabform,_hospitalcount);
  }

  function createTransport(bytes32 waremGuid, bytes32 transportGuid, bytes32 waretGuid, uint lotid) public {
    _waremtransportGuids.push(waremGuid);
    _transportersGuids.push(transportGuid);
    _lotidtransport.push(lotid);
    _warettransportGuids.push(waretGuid);
    _transportStatus.push(0);
  }

  function viewTransport() public view returns(bytes32[] memory, bytes32[] memory, bytes32[] memory, uint[] memory, uint[] memory) {
    return(_waremtransportGuids,_transportersGuids,_warettransportGuids,_transportStatus,_lotidtransport);
  }

  function updateTransport(uint lotid,uint status) public {
    uint i;
    for(i=0;i<_lotidtransport.length;i++) {
      if(_lotidtransport[i]==lotid) {
        _transportStatus[i]=status;
      }
    }
  }

  function createLot(bytes32 lotmanuGuid,uint lotid,uint lotpillcount,string memory lotlabform) public {
    _lotmanuGuids.push(lotmanuGuid);
    _lotid.push(lotid);
    _lotpillcount.push(lotpillcount);
    _lotlabform.push(lotlabform);
    _lotstatus.push(1);
  }

  function viewLots() public view returns(bytes32[] memory, uint[] memory,uint[] memory,string[] memory,uint[] memory) {
    return(_lotmanuGuids,_lotid,_lotpillcount,_lotlabform,_lotstatus);
  }

  function allocateLotWareM(bytes32 lotmanuGuid,uint lotid, bytes32 lotwarehouseGuid) public {
    uint i;
    for(i=0;i<_lotid.length;i++) {
      if(_lotid[i]==lotid) {
        _lotstatus[i]=0;
      }
    }
    _lotmanuwarehousemGuids.push(lotmanuGuid);
    _lotwarehousemGuids.push(lotwarehouseGuid);
    _lotidwarehousem.push(lotid); 
  }

  function viewLotWareM() public view returns (bytes32[] memory, bytes32[] memory, uint[] memory) {
    return (_lotmanuwarehousemGuids,_lotwarehousemGuids,_lotidwarehousem);
  }

  function addLabManufacturer(
    bytes32 labGuid,
    bytes32 labmanuGuid,
    string memory manuName,
    string memory labform
  ) public {
    _labGuids.push(labGuid);
    _labmanuGuids.push(labmanuGuid);
    _labmanuNames.push(manuName);
    _labform.push(labform);

    // keep feedback arrays aligned
    _labfeeds.push();
    _labfeedAuthors.push();
  }

  mapping(bytes32 => string[]) private manufacturerFormulas;

  function assignFormula(bytes32 manuGuid, string memory formula) public {
    manufacturerFormulas[manuGuid].push(formula);
  }

  function viewLabManufacturers() public view returns (
    bytes32[] memory, bytes32[] memory, string[] memory, string[] memory
  ) {
    return (_labGuids, _labmanuGuids, _labmanuNames, _labform);
  }

  function addLabFeedback(uint labIndex, string memory feed, bytes32 authorGuid) public { 
    require(labIndex < _labform.length, "Invalid lab index"); 
    _labfeeds[labIndex].push(feed);
    _labfeedAuthors[labIndex].push(authorGuid);   // record author GUID        
  }

  function viewLabFeedback() public view returns(string[] memory, string[][] memory, bytes32[][] memory) {
    return (_labform, _labfeeds, _labfeedAuthors);
  }
}