pragma solidity ^0.8.0;

contract DeviceStore {

    struct Device {
        string brand;
        string model;
        string workingCondition;
        uint physicalScore;
        uint damageScore;
        uint refurbishValue;
        string recommendation;
        uint timestamp;
    }

    Device[] public devices;

    function storeDevice(
        string memory _brand,
        string memory _model,
        string memory _workingCondition,
        uint _physicalScore,
        uint _damageScore,
        uint _refurbishValue,
        string memory _recommendation
    ) public {

        devices.push(Device(
            _brand,
            _model,
            _workingCondition,
            _physicalScore,
            _damageScore,
            _refurbishValue,
            _recommendation,
            block.timestamp
        ));
    }

    function getDeviceCount() public view returns(uint){
        return devices.length;
    }
}