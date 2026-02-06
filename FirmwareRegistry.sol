// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/**
 * @title FirmwareRegistry
 * @dev Firmware integrity verification with versioning and anti-rollback protection
 */
contract FirmwareRegistry {

    struct FirmwareInfo {
        bytes32 firmwareHash;
        uint256 timestamp;
        address registeredBy;
        bool exists;
    }

    // deviceId => version => firmware info
    mapping(bytes32 => mapping(uint256 => FirmwareInfo)) private firmwareRegistry;

    // deviceId => latest firmware version
    mapping(bytes32 => uint256) public latestVersion;

    address public owner;

    event FirmwareRegistered(
        bytes32 indexed deviceId,
        uint256 indexed version,
        bytes32 firmwareHash,
        address indexed registeredBy,
        uint256 timestamp
    );

    event FirmwareVerified(
        bytes32 indexed deviceId,
        uint256 indexed version,
        bytes32 firmwareHash,
        bool isValid,
        bool rollbackBlocked,
        address indexed verifiedBy,
        uint256 timestamp
    );

    event RollbackAttempted(
        bytes32 indexed deviceId,
        uint256 attemptedVersion,
        uint256 currentLatestVersion,
        address indexed attemptedBy,
        uint256 timestamp
    );

    modifier onlyOwner() {
        require(msg.sender == owner, "Only owner allowed");
        _;
    }

    constructor() {
        owner = msg.sender;
    }

    function registerFirmware(
        bytes32 deviceId,
        uint256 version,
        bytes32 firmwareHash
    ) external {
        require(deviceId != bytes32(0), "Invalid deviceId");
        require(firmwareHash != bytes32(0), "Invalid firmware hash");
        require(version > latestVersion[deviceId], "Rollback blocked");

        FirmwareInfo storage existing = firmwareRegistry[deviceId][version];
        require(!existing.exists, "Version already exists");

        firmwareRegistry[deviceId][version] = FirmwareInfo({
            firmwareHash: firmwareHash,
            timestamp: block.timestamp,
            registeredBy: msg.sender,
            exists: true
        });

        latestVersion[deviceId] = version;

        emit FirmwareRegistered(
            deviceId,
            version,
            firmwareHash,
            msg.sender,
            block.timestamp
        );
    }

    function verifyFirmwareView(
        bytes32 deviceId,
        uint256 version,
        bytes32 firmwareHash
    ) external view returns (bool isValid, bool rollbackBlocked) {

        FirmwareInfo memory info = firmwareRegistry[deviceId][version];
        if (!info.exists) return (false, false);

        if (version < latestVersion[deviceId]) {
            return (false, true);
        }

        return (firmwareHash == info.firmwareHash, false);
    }

    function verifyFirmwareTx(
        bytes32 deviceId,
        uint256 version,
        bytes32 firmwareHash
    ) external returns (bool isValid) {

        FirmwareInfo memory info = firmwareRegistry[deviceId][version];

        if (!info.exists) {
            emit FirmwareVerified(
                deviceId,
                version,
                firmwareHash,
                false,
                false,
                msg.sender,
                block.timestamp
            );
            return false;
        }

        if (version < latestVersion[deviceId]) {
            emit RollbackAttempted(
                deviceId,
                version,
                latestVersion[deviceId],
                msg.sender,
                block.timestamp
            );

            emit FirmwareVerified(
                deviceId,
                version,
                firmwareHash,
                false,
                true,
                msg.sender,
                block.timestamp
            );
            return false;
        }

        isValid = (firmwareHash == info.firmwareHash);

        emit FirmwareVerified(
            deviceId,
            version,
            firmwareHash,
            isValid,
            false,
            msg.sender,
            block.timestamp
        );

        return isValid;
    }

    function getFirmwareInfo(
        bytes32 deviceId,
        uint256 version
    ) external view returns (
        bytes32 firmwareHash,
        uint256 timestamp,
        address registeredBy,
        bool exists
    ) {
        FirmwareInfo memory info = firmwareRegistry[deviceId][version];
        return (
            info.firmwareHash,
            info.timestamp,
            info.registeredBy,
            info.exists
        );
    }

    function getLatestVersion(
        bytes32 deviceId
    ) external view returns (uint256) {
        return latestVersion[deviceId];
    }

    function deviceIdFromString(
        string calldata deviceIdString
    ) external pure returns (bytes32) {
        return keccak256(abi.encodePacked(deviceIdString));
    }
}
