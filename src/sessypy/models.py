"""Typed response models for Sessy API payloads.

The models in this module describe the JSON payloads returned by the
Sessy Dongle (D) and P1 meter (P) APIs documented in the project docs.
"""

from typing import Literal, NotRequired, TypedDict

from .const import SessyModbusState, SessyP1State, SessyPowerStrategy, SessySystemState


class Phase(TypedDict):
    """Single phase grid/renewable power data."""

    voltage_rms: float
    current_rms: float
    power: int


class PowerStatusV1Device(TypedDict):
    """Status object returned by /api/v1/power/status."""

    state_of_charge: float
    power: int
    external_power: int
    pack_voltage: int
    power_setpoint: int
    strategy_setpoint: int
    system_state: SessySystemState
    system_state_details: str
    frequency: int
    inverter_current_ma: int
    strategy_overridden: bool


class PowerStatusV1(TypedDict):
    """Full v1 Dongle power status payload."""

    sessy: PowerStatusV1Device
    renewable_energy_phase1: Phase
    renewable_energy_phase2: Phase
    renewable_energy_phase3: Phase


class OperatingState(TypedDict):
    """Operating state flags returned by /api/v2/power/status."""

    initialising: bool
    error: bool
    standby: bool
    empty: bool
    full: bool
    grid_directives_active: bool
    battery_recovery: bool
    battery_dead: bool


class InverterStatus(TypedDict):
    """Status and setpoint details for an inverter."""

    phase: float
    power: float
    current: float
    actual_setpoint_power: float
    strategy_setpoint_power: float | None
    power_range_start: float
    power_range_end: float
    index: NotRequired[float]


class PowerStatusV2Device(TypedDict):
    """Sessy device status returned by /api/v2/power/status."""

    state_of_charge: float
    external_power: float
    pack_voltage: float
    operating_state: OperatingState
    total_power: float
    strategy_overridden: bool
    total_power_range_start: float
    total_power_range_end: float
    total_setpoint: float | None
    override_setpoint: float | None
    inverters: list[InverterStatus]


class GridStatus(TypedDict):
    """Grid measurements returned by /api/v2/power/status."""

    phase_voltage: list[float]
    frequency: float


class SolarStatus(TypedDict):
    """Solar measurements returned by /api/v2/power/status."""

    pv_power: list[float]
    pv_current: list[float]


class PowerStatusV2(TypedDict):
    """Full v2 Dongle power status payload."""

    sessy: PowerStatusV2Device
    grid: GridStatus
    solar: SolarStatus


class ActivePowerStrategy(TypedDict):
    """Active power strategy response."""

    strategy: SessyPowerStrategy
    status: str


class PowerSetpoint(TypedDict):
    """Setpoint payload for /api/v1/power/setpoint."""

    setpoint: int


class EnergyValue(TypedDict):
    """Import/export energy totals for a device or phase."""

    import_wh: float
    export_wh: float


class EnergyStatus(TypedDict):
    """Energy meter totals returned by /api/v1/energy/status."""

    sessy_energy: EnergyValue
    energy_phase1: EnergyValue
    energy_phase2: EnergyValue
    energy_phase3: EnergyValue


class DynamicScheduleEntry(TypedDict):
    """Scheduled power slot from the dynamic schedule API."""

    start_time: int
    end_time: int
    power: int


class EnergyPrice(TypedDict):
    """Price slot from the dynamic schedule API."""

    start_time: int
    end_time: int
    price: int


class DynamicSchedule(TypedDict):
    """Dynamic schedule payload from /api/v2/dynamic/schedule."""

    dynamic_schedule: list[DynamicScheduleEntry] | None
    energy_prices: list[EnergyPrice] | None


class ModbusPhaseDetails(TypedDict):
    """Modbus meter data for a single phase."""

    voltage: float
    current: float
    power: float


class ModbusDetails(TypedDict):
    """Payload returned by /api/v1/modbus/details."""

    status: str
    phase_1: ModbusPhaseDetails
    phase_2: ModbusPhaseDetails
    phase_3: ModbusPhaseDetails
    total_power: float
    total_import: float
    total_export: float
    device_type: str
    device_uid: str
    time_since: float
    state: SessyModbusState


class P1Details(TypedDict):
    """Payload returned by /api/v2/p1/details."""

    status: str
    state: SessyP1State
    dsmr_version: int
    header_info: str
    equipment_identifier: str
    date_time: str
    power_consumed_tariff1: float
    power_produced_tariff1: float
    power_consumed_tariff2: float
    power_produced_tariff2: float
    tariff_indicator: int
    power_consumed: float
    power_produced: float
    power_total: float
    power_failure_any_phase: int
    long_power_failure_any_phase: int
    voltage_sag_count_l1: int
    voltage_sag_count_l2: int
    voltage_sag_count_l3: int
    voltage_swell_count_l1: int
    voltage_swell_count_l2: int
    voltage_swell_count_l3: int
    voltage_l1: float
    voltage_l2: float
    voltage_l3: float
    current_l1: float
    current_l2: float
    current_l3: float
    power_consumed_l1: float
    power_consumed_l2: float
    power_consumed_l3: float
    power_produced_l1: float
    power_produced_l2: float
    power_produced_l3: float
    gas_meter_equipment_identifier: str
    gas_meter_value_time: str
    gas_meter_value: float


class GridTargetGet(TypedDict):
    """Grid target response returned by GET /api/v1/meter/grid_target."""

    status: str
    grid_target: int


class NetworkInterfaceStatus(TypedDict):
    """Network interface details returned by /api/v1/network/status."""

    ip_addr: str
    mac: str


class WifiStatus(NetworkInterfaceStatus):
    """Wireless connection details returned by /api/v1/network/status."""

    rssi: int
    ssid: str | None


class NetworkStatus(TypedDict):
    """Network status returned by /api/v1/network/status."""

    wifi_sta: WifiStatus
    eth: NetworkInterfaceStatus


class GridTargetSet(TypedDict):
    """Grid target payload used by POST /api/v1/meter/grid_target."""

    grid_target: int


class ApiOkResponse(TypedDict):
    """Generic success response returned by several API endpoints."""

    status: Literal["ok"]


__all__ = [
    "ActivePowerStrategy",
    "ApiOkResponse",
    "DynamicSchedule",
    "DynamicScheduleEntry",
    "EnergyPrice",
    "EnergyStatus",
    "EnergyValue",
    "GridStatus",
    "GridTargetGet",
    "GridTargetSet",
    "InverterStatus",
    "ModbusDetails",
    "ModbusPhaseDetails",
    "NetworkInterfaceStatus",
    "NetworkStatus",
    "OperatingState",
    "P1Details",
    "Phase",
    "PowerSetpoint",
    "PowerStatusV1",
    "PowerStatusV1Device",
    "PowerStatusV2",
    "PowerStatusV2Device",
    "SolarStatus",
    "WifiStatus",
]
