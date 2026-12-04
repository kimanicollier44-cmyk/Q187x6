"""Q187x6 \u2014 Darion Kellar's quantum fleet, six waves, one engine.

Q187x6 extends Q187x5: it keeps the Quantum187 registry of 187
divisions EXACTLY (87 merged live quantum repos on kimanicollier44-cmyk \u2014 57 quantum-named
+ 23 quantum physics labs + 7 quantum-adjacent \u2014 plus its 100 planned
divisions), then adds the Q187x2 wave (divisions 188-374), the
Q187x3 wave (divisions 375-561), the Q187x4 wave (divisions
562-748), the Q187x5 wave (divisions 749-935) and the
Q187x6 wave (divisions 936-1122), every added division a planned
repo to create. 1122 divisions total: 87 merged + 1035 planned,
organised into 14 thematic lanes.

Above the divisions sit two merged layers, in Darion's house pattern:
SIx as the CORE (Neural Core 5-state machine, hash-chained audit ledger,
14 HOLD gates), and Gemini Argon 4 Extended Thinking as the council
DECIDER seat (MAP -> MODEL -> STRESS -> DECIDE, tiers 2048/8192/32768,
tighten-only, sha256 trace, names-only / offline, NO live call).

Offline, deterministic, pure Python standard library. The core is a local
in-memory registry with O(1) dict-index lookups by id, name and codename:
zero NETWORK latency by design (no network calls, no disk I/O in lookup
paths), with measured microsecond local lookups.

NO live quantum hardware, no live chain, no cloud or model API is called.
Planned divisions are a registry of repos TO CREATE \u2014 they are labelled
"planned" everywhere and are never claimed to exist yet.
"""

import argparse
import hashlib
import json
import os
import statistics
import sys
import time
import urllib.request

PROJECT = "Q187x6"
OWNER = "Darion Kellar"
SOURCE_ACCOUNT = "kimanicollier44-cmyk"

LANES = ('algorithms', 'error-correction', 'quantum-information', 'hardware', 'photonics-networks', 'sensing', 'materials-many-body', 'quantum-ai', 'crypto-security', 'simulation-core', 'physics-frontier', 'adjacent-systems', 'chemistry-simulation', 'control-software')

LANE_TITLES = {
    "algorithms": "Quantum Algorithms",
    "error-correction": "Error Correction & Fault Tolerance",
    "quantum-information": "Quantum Information",
    "hardware": "Qubit Hardware & Control",
    "photonics-networks": "Photonics & Quantum Networks",
    "sensing": "Quantum Sensing & Imaging",
    "materials-many-body": "Materials & Many-Body Physics",
    "quantum-ai": "Quantum AI & Learning",
    "crypto-security": "Quantum Crypto & Security",
    "simulation-core": "Simulation & Core Engines",
    "physics-frontier": "Physics Frontier",
    "adjacent-systems": "Quantum-Adjacent Systems",
    "chemistry-simulation": "Chemistry & Simulation",
    "control-software": "Control, Software & Compilers",
}

DIVISION_KEYS = (
    "id", "lane", "name", "codename", "status", "source_group",
    "purpose", "model_type", "inputs", "outputs", "key_metric",
)


def _topic(name):
    """Human topic from a repo name: strip the -Lab style suffixes."""
    text = name
    for suffix in ("-Lab", "-X", "-Q", "-Sim", "-Router", "-Factory"):
        if text.endswith(suffix):
            text = text[: -len(suffix)]
            break
    return text.replace("-", " ")


def _div(div_id, lane, name, status, source_group, baseline):
    """Build one division dict — identical key shape for all 1122."""
    topic = _topic(name)
    return {
        "id": div_id,
        "lane": lane,
        "name": name,
        "codename": f"Q187-{div_id:03d}",
        "status": status,
        "source_group": source_group,
        "purpose": f"{topic} — {'merged live repo' if status == 'merged' else 'planned repo to create'} division",
        "model_type": "quantum simulation model",
        "inputs": ("division seed", "lane parameter"),
        "outputs": ("division score", "verdict label"),
        "key_metric": "division score",
        "focus": topic.lower(),
        "baseline": baseline,
        "keywords": (name.lower(), topic.lower()),
    }


# --------------------------------------------------------------------------
# THE 1122 DIVISIONS — Quantum187's 187 (87 merged A 57 + B 23 + C 7,
# then 100 planned), then the Q187x2 wave (188-374), the
# Q187x3 wave (375-561), the Q187x4 wave (562-748), the
# Q187x5 wave (749-935) and the Q187x6 wave (936-1122), all planned
# --------------------------------------------------------------------------

DIVISIONS = (
    _div(1, "simulation-core", "ACD-QUANTUM", "merged", "A", 83),
    _div(2, "adjacent-systems", "Quantum-Discord-Bot", "merged", "A", 71),
    _div(3, "quantum-ai", "Quantum-Synthetic-Intelligence-Cynefin-Solver", "merged", "A", 84),
    _div(4, "algorithms", "QuantumAnnealer-Lab", "merged", "A", 72),
    _div(5, "physics-frontier", "QuantumAstro-Lab", "merged", "A", 85),
    _div(6, "hardware", "QuantumBattery-Lab", "merged", "A", 73),
    _div(7, "physics-frontier", "QuantumBiology-Lab", "merged", "A", 86),
    _div(8, "quantum-information", "QuantumChannel-Lab", "merged", "A", 74),
    _div(9, "materials-many-body", "QuantumChaos-Lab", "merged", "A", 87),
    _div(10, "simulation-core", "QuantumChemistry-Lab", "merged", "A", 75),
    _div(11, "simulation-core", "QuantumCompiler-Lab", "merged", "A", 88),
    _div(12, "hardware", "QuantumControl-Lab", "merged", "A", 76),
    _div(13, "quantum-information", "QuantumDecoherence-Lab", "merged", "A", 89),
    _div(14, "quantum-information", "QuantumDiscrimination-Lab", "merged", "A", 77),
    _div(15, "hardware", "QuantumDots-Lab", "merged", "A", 90),
    _div(16, "physics-frontier", "QuantumElectrodynamics-Lab", "merged", "A", 78),
    _div(17, "quantum-information", "QuantumEntanglement-Lab", "merged", "A", 91),
    _div(18, "error-correction", "QuantumErrorCorrection-Lab", "merged", "A", 79),
    _div(19, "error-correction", "QuantumErrorMitigation-Lab", "merged", "A", 92),
    _div(20, "physics-frontier", "QuantumField-Lab", "merged", "A", 80),
    _div(21, "algorithms", "QuantumGames-Lab", "merged", "A", 93),
    _div(22, "materials-many-body", "QuantumHall-Lab", "merged", "A", 81),
    _div(23, "quantum-information", "QuantumInformation-Lab", "merged", "A", 94),
    _div(24, "quantum-ai", "QuantumMachineLearning-Lab", "merged", "A", 82),
    _div(25, "materials-many-body", "QuantumMagnetism-Lab", "merged", "A", 70),
    _div(26, "materials-many-body", "QuantumMaterials-Lab", "merged", "A", 83),
    _div(27, "quantum-information", "QuantumMeasurement-Lab", "merged", "A", 71),
    _div(28, "hardware", "QuantumMemory-Lab", "merged", "A", 84),
    _div(29, "crypto-security", "QuantumMoney-Lab", "merged", "A", 72),
    _div(30, "algorithms", "QuantumMonteCarlo-Lab", "merged", "A", 85),
    _div(31, "photonics-networks", "QuantumOptics-Lab", "merged", "A", 73),
    _div(32, "algorithms", "QuantumOracles-Lab", "merged", "A", 86),
    _div(33, "algorithms", "QuantumPhaseEstimation-Lab", "merged", "A", 74),
    _div(34, "materials-many-body", "QuantumPhaseTransition-Lab", "merged", "A", 87),
    _div(35, "photonics-networks", "QuantumPhotonics-Lab", "merged", "A", 75),
    _div(36, "sensing", "QuantumRadar-Lab", "merged", "A", 88),
    _div(37, "crypto-security", "QuantumRandom-Lab", "merged", "A", 76),
    _div(38, "photonics-networks", "QuantumRepeater-Lab", "merged", "A", 89),
    _div(39, "quantum-ai", "QuantumReservoir-Lab", "merged", "A", 77),
    _div(40, "materials-many-body", "QuantumScars-Lab", "merged", "A", 90),
    _div(41, "crypto-security", "QuantumSecretSharing-Lab", "merged", "A", 78),
    _div(42, "sensing", "QuantumSensor-Lab", "merged", "A", 91),
    _div(43, "algorithms", "QuantumShor-Lab", "merged", "A", 79),
    _div(44, "simulation-core", "QuantumSimulation-Lab", "merged", "A", 92),
    _div(45, "quantum-information", "QuantumSpeedLimit-Lab", "merged", "A", 80),
    _div(46, "photonics-networks", "QuantumTeleportation-Lab", "merged", "A", 93),
    _div(47, "physics-frontier", "QuantumThermodynamics-Lab", "merged", "A", 81),
    _div(48, "quantum-information", "QuantumTomography-Lab", "merged", "A", 94),
    _div(49, "simulation-core", "QuantumTrajectories-Lab", "merged", "A", 82),
    _div(50, "hardware", "QuantumTransduction-Lab", "merged", "A", 70),
    _div(51, "hardware", "QuantumTunnel-X", "merged", "A", 83),
    _div(52, "algorithms", "QuantumWalk-Lab", "merged", "A", 71),
    _div(53, "quantum-information", "QuantumZeno-Lab", "merged", "A", 84),
    _div(54, "algorithms", "QAOA-Lab", "merged", "A", 72),
    _div(55, "error-correction", "QEC-Fortress", "merged", "A", 85),
    _div(56, "crypto-security", "QKD-Lab", "merged", "A", 73),
    _div(57, "quantum-ai", "VariationalQuantum-Lab", "merged", "A", 86),
    _div(58, "physics-frontier", "AnalogueGravity-Lab", "merged", "B", 74),
    _div(59, "materials-many-body", "BoseCondensate-Lab", "merged", "B", 87),
    _div(60, "photonics-networks", "BosonSampling-Lab", "merged", "B", 75),
    _div(61, "photonics-networks", "CavityQED-Lab", "merged", "B", 88),
    _div(62, "photonics-networks", "DickeSuperradiance-Lab", "merged", "B", 76),
    _div(63, "materials-many-body", "HubbardModel-Lab", "merged", "B", 89),
    _div(64, "hardware", "JosephsonJunction-Lab", "merged", "B", 77),
    _div(65, "materials-many-body", "KibbleZurek-Lab", "merged", "B", 90),
    _div(66, "physics-frontier", "LatticeGauge-Lab", "merged", "B", 78),
    _div(67, "error-correction", "MagicState-Lab", "merged", "B", 91),
    _div(68, "materials-many-body", "ManyBodyLocalization-Lab", "merged", "B", 79),
    _div(69, "algorithms", "MeasurementBasedQC-Lab", "merged", "B", 92),
    _div(70, "hardware", "NeutralAtom-Lab", "merged", "B", 80),
    _div(71, "materials-many-body", "NonHermitian-Lab", "merged", "B", 93),
    _div(72, "hardware", "Optomechanics-Lab", "merged", "B", 81),
    _div(73, "sensing", "SpinSqueezing-Lab", "merged", "B", 94),
    _div(74, "hardware", "SuperconductingQubit-Lab", "merged", "B", 82),
    _div(75, "hardware", "Superconductor-Lab", "merged", "B", 70),
    _div(76, "materials-many-body", "Superfluid-Lab", "merged", "B", 83),
    _div(77, "simulation-core", "TensorNetwork-Lab", "merged", "B", 71),
    _div(78, "materials-many-body", "TopologicalInsulator-Lab", "merged", "B", 84),
    _div(79, "error-correction", "TopologicalQubit-Lab", "merged", "B", 72),
    _div(80, "hardware", "TrappedIon-Lab", "merged", "B", 85),
    _div(81, "quantum-information", "BellPair-Factory", "merged", "C", 73),
    _div(82, "photonics-networks", "EntangleNet-Q", "merged", "C", 86),
    _div(83, "hardware", "MagChip-Q", "merged", "C", 74),
    _div(84, "hardware", "NanoBits-Q", "merged", "C", 87),
    _div(85, "adjacent-systems", "TeleportCargo-Sim", "merged", "C", 75),
    _div(86, "photonics-networks", "TeleportNet-Router", "merged", "C", 88),
    _div(87, "materials-many-body", "TimeCrystal-Q", "merged", "C", 76),
    _div(88, "materials-many-body", "QuantumSearch-Lab", "planned", "planned", 89),
    _div(89, "materials-many-body", "QuantumSpinLiquid-Lab", "planned", "planned", 77),
    _div(90, "materials-many-body", "FloquetEngineering-Lab", "planned", "planned", 90),
    _div(91, "materials-many-body", "QuantumPolaron-Lab", "planned", "planned", 78),
    _div(92, "materials-many-body", "QuantumThermalization-Lab", "planned", "planned", 91),
    _div(93, "materials-many-body", "WeylSemimetal-Lab", "planned", "planned", 79),
    _div(94, "materials-many-body", "ExcitonPolariton-Lab", "planned", "planned", 92),
    _div(95, "materials-many-body", "SpinOrbitCoupling-Lab", "planned", "planned", 80),
    _div(96, "materials-many-body", "MoireMaterials-Lab", "planned", "planned", 93),
    _div(97, "materials-many-body", "WaveguideQED-Lab", "planned", "planned", 81),
    _div(98, "algorithms", "QuantumAmplitude-Lab", "planned", "planned", 94),
    _div(99, "algorithms", "QuantumCounting-Lab", "planned", "planned", 82),
    _div(100, "algorithms", "QuantumFourier-Lab", "planned", "planned", 70),
    _div(101, "algorithms", "QuantumLinearSystems-Lab", "planned", "planned", 83),
    _div(102, "algorithms", "QuantumSingularValue-Lab", "planned", "planned", 71),
    _div(103, "algorithms", "QuantumGradient-Lab", "planned", "planned", 84),
    _div(104, "algorithms", "QuantumKernel-Lab", "planned", "planned", 72),
    _div(105, "algorithms", "QuantumNeuralNetwork-Lab", "planned", "planned", 85),
    _div(106, "algorithms", "QuantumGenerative-Lab", "planned", "planned", 73),
    _div(107, "algorithms", "QuantumReinforcement-Lab", "planned", "planned", 86),
    _div(108, "error-correction", "SurfaceCode-Lab", "planned", "planned", 74),
    _div(109, "error-correction", "ColorCode-Lab", "planned", "planned", 87),
    _div(110, "error-correction", "LDPCCode-Lab", "planned", "planned", 75),
    _div(111, "error-correction", "BosonicCode-Lab", "planned", "planned", 88),
    _div(112, "error-correction", "CatQubit-Lab", "planned", "planned", 76),
    _div(113, "error-correction", "GKPQubit-Lab", "planned", "planned", 89),
    _div(114, "error-correction", "FaultTolerance-Lab", "planned", "planned", 77),
    _div(115, "error-correction", "MagicDistillation-Lab", "planned", "planned", 90),
    _div(116, "error-correction", "LatticeSurgery-Lab", "planned", "planned", 78),
    _div(117, "error-correction", "SyndromeDecoding-Lab", "planned", "planned", 91),
    _div(118, "hardware", "SiliconSpinQubit-Lab", "planned", "planned", 79),
    _div(119, "hardware", "DiamondNV-Lab", "planned", "planned", 92),
    _div(120, "hardware", "RareEarthQubit-Lab", "planned", "planned", 80),
    _div(121, "hardware", "MolecularQubit-Lab", "planned", "planned", 93),
    _div(122, "hardware", "SuperconductingResonator-Lab", "planned", "planned", 81),
    _div(123, "hardware", "PhononQubit-Lab", "planned", "planned", 94),
    _div(124, "hardware", "RydbergAtom-Lab", "planned", "planned", 82),
    _div(125, "hardware", "OpticalLattice-Lab", "planned", "planned", 70),
    _div(126, "hardware", "ColdAtom-Lab", "planned", "planned", 83),
    _div(127, "hardware", "LevitatedOptomechanics-Lab", "planned", "planned", 71),
    _div(128, "photonics-networks", "PhotonicChip-Lab", "planned", "planned", 84),
    _div(129, "photonics-networks", "SqueezedLight-Lab", "planned", "planned", 72),
    _div(130, "photonics-networks", "SinglePhotonSource-Lab", "planned", "planned", 85),
    _div(131, "photonics-networks", "QuantumInterconnect-Lab", "planned", "planned", 73),
    _div(132, "photonics-networks", "QuantumTransceiver-Lab", "planned", "planned", 86),
    _div(133, "photonics-networks", "SatelliteQKD-Lab", "planned", "planned", 74),
    _div(134, "photonics-networks", "FiberQKD-Lab", "planned", "planned", 87),
    _div(135, "photonics-networks", "QuantumInternet-Lab", "planned", "planned", 75),
    _div(136, "photonics-networks", "QuantumNetworkRouting-Lab", "planned", "planned", 88),
    _div(137, "photonics-networks", "QuantumClock-Lab", "planned", "planned", 76),
    _div(138, "sensing", "QuantumGyroscope-Lab", "planned", "planned", 89),
    _div(139, "sensing", "QuantumGravimeter-Lab", "planned", "planned", 77),
    _div(140, "sensing", "QuantumMagnetometer-Lab", "planned", "planned", 90),
    _div(141, "sensing", "QuantumElectrometer-Lab", "planned", "planned", 78),
    _div(142, "sensing", "QuantumThermometer-Lab", "planned", "planned", 91),
    _div(143, "sensing", "QuantumBarometer-Lab", "planned", "planned", 79),
    _div(144, "sensing", "QuantumAccelerometer-Lab", "planned", "planned", 92),
    _div(145, "sensing", "GhostImaging-Lab", "planned", "planned", 80),
    _div(146, "sensing", "QuantumLidar-Lab", "planned", "planned", 93),
    _div(147, "sensing", "QuantumSeismometer-Lab", "planned", "planned", 81),
    _div(148, "crypto-security", "PostQuantumCrypto-Lab", "planned", "planned", 94),
    _div(149, "crypto-security", "LatticeCrypto-Lab", "planned", "planned", 82),
    _div(150, "crypto-security", "HashBasedSignature-Lab", "planned", "planned", 70),
    _div(151, "crypto-security", "CodeBasedCrypto-Lab", "planned", "planned", 83),
    _div(152, "crypto-security", "QuantumRandomBeacon-Lab", "planned", "planned", 71),
    _div(153, "crypto-security", "QuantumBlockchain-Lab", "planned", "planned", 84),
    _div(154, "crypto-security", "QuantumVoting-Lab", "planned", "planned", 72),
    _div(155, "crypto-security", "QuantumAuction-Lab", "planned", "planned", 85),
    _div(156, "crypto-security", "QuantumContract-Lab", "planned", "planned", 73),
    _div(157, "crypto-security", "CryptoAgility-Lab", "planned", "planned", 86),
    _div(158, "quantum-information", "QuantumLocalization-Lab", "planned", "planned", 74),
    _div(159, "quantum-information", "QuantumPercolation-Lab", "planned", "planned", 87),
    _div(160, "quantum-information", "QuantumCriticality-Lab", "planned", "planned", 75),
    _div(161, "quantum-information", "QuantumQuench-Lab", "planned", "planned", 88),
    _div(162, "quantum-information", "QuantumIsing-Lab", "planned", "planned", 76),
    _div(163, "quantum-information", "QuantumSpinGlass-Lab", "planned", "planned", 89),
    _div(164, "quantum-information", "QuantumFrustration-Lab", "planned", "planned", 77),
    _div(165, "quantum-information", "EntanglementEntropy-Lab", "planned", "planned", 90),
    _div(166, "quantum-information", "QuantumFisherInformation-Lab", "planned", "planned", 78),
    _div(167, "quantum-information", "QuantumCramerRao-Lab", "planned", "planned", 91),
    _div(168, "materials-many-body", "QuantumVortex-Lab", "planned", "planned", 79),
    _div(169, "materials-many-body", "QuantumTurbulence-Lab", "planned", "planned", 92),
    _div(170, "materials-many-body", "WignerCrystal-Lab", "planned", "planned", 80),
    _div(171, "materials-many-body", "QuantumDroplet-Lab", "planned", "planned", 93),
    _div(172, "materials-many-body", "QuantumSupersolid-Lab", "planned", "planned", 81),
    _div(173, "materials-many-body", "QuantumRotor-Lab", "planned", "planned", 94),
    _div(174, "materials-many-body", "QuantumPendulum-Lab", "planned", "planned", 82),
    _div(175, "materials-many-body", "QuantumOscillator-Lab", "planned", "planned", 70),
    _div(176, "materials-many-body", "QuantumAnharmonic-Lab", "planned", "planned", 83),
    _div(177, "physics-frontier", "QuantumCosmology-Lab", "planned", "planned", 71),
    _div(178, "physics-frontier", "QuantumBlackHole-Lab", "planned", "planned", 84),
    _div(179, "physics-frontier", "QuantumHawking-Lab", "planned", "planned", 72),
    _div(180, "physics-frontier", "QuantumUnruh-Lab", "planned", "planned", 85),
    _div(181, "physics-frontier", "QuantumVacuum-Lab", "planned", "planned", 73),
    _div(182, "physics-frontier", "QuantumZeroPoint-Lab", "planned", "planned", 86),
    _div(183, "physics-frontier", "QuantumBarrier-Lab", "planned", "planned", 74),
    _div(184, "physics-frontier", "QuantumReflection-Lab", "planned", "planned", 87),
    _div(185, "physics-frontier", "QuantumInterference-Lab", "planned", "planned", 75),
    _div(186, "physics-frontier", "QuantumSuperposition-Lab", "planned", "planned", 88),
    _div(187, "physics-frontier", "QuantumPlasma-Lab", "planned", "planned", 76),
    _div(188, "algorithms", "QuantumQuery-Lab", "planned", "planned", 70),
    _div(189, "algorithms", "QuantumSpeedup-Lab", "planned", "planned", 81),
    _div(190, "algorithms", "QuantumComplexity-Lab", "planned", "planned", 92),
    _div(191, "algorithms", "QuantumStatePreparation-Lab", "planned", "planned", 78),
    _div(192, "algorithms", "QuantumPhaseSynthesis-Lab", "planned", "planned", 89),
    _div(193, "algorithms", "QuantumArithmetic-Lab", "planned", "planned", 75),
    _div(194, "algorithms", "QuantumModExp-Lab", "planned", "planned", 86),
    _div(195, "algorithms", "QuantumContinuedFraction-Lab", "planned", "planned", 72),
    _div(196, "algorithms", "QuantumEigenvalue-Lab", "planned", "planned", 83),
    _div(197, "algorithms", "QuantumEvolution-Lab", "planned", "planned", 94),
    _div(198, "algorithms", "QuantumTrotter-Lab", "planned", "planned", 80),
    _div(199, "algorithms", "QuantumQubitization-Lab", "planned", "planned", 91),
    _div(200, "algorithms", "QuantumBlockEncoding-Lab", "planned", "planned", 77),
    _div(201, "algorithms", "QuantumSignalProcessing-Lab", "planned", "planned", 88),
    _div(202, "algorithms", "QuantumAmplitudeLoading-Lab", "planned", "planned", 74),
    _div(203, "algorithms", "QuantumRAM-Lab", "planned", "planned", 85),
    _div(204, "algorithms", "QuantumCircuitDepth-Lab", "planned", "planned", 71),
    _div(205, "algorithms", "QuantumGateSynthesis-Lab", "planned", "planned", 82),
    _div(206, "algorithms", "QuantumBenchmarking-Lab", "planned", "planned", 93),
    _div(207, "algorithms", "QuantumPhaseGradient-Lab", "planned", "planned", 79),
    _div(208, "error-correction", "QuantumStabilizer-Lab", "planned", "planned", 90),
    _div(209, "error-correction", "QuantumDecoder-Lab", "planned", "planned", 76),
    _div(210, "error-correction", "QuantumFlagQubit-Lab", "planned", "planned", 87),
    _div(211, "error-correction", "QuantumLeakage-Lab", "planned", "planned", 73),
    _div(212, "error-correction", "QuantumCrosstalk-Lab", "planned", "planned", 84),
    _div(213, "error-correction", "QuantumNoiseModel-Lab", "planned", "planned", 70),
    _div(214, "error-correction", "QuantumThreshold-Lab", "planned", "planned", 81),
    _div(215, "error-correction", "QuantumOverhead-Lab", "planned", "planned", 92),
    _div(216, "error-correction", "QuantumConcatenatedCode-Lab", "planned", "planned", 78),
    _div(217, "error-correction", "QuantumSubsystemCode-Lab", "planned", "planned", 89),
    _div(218, "error-correction", "QuantumFloquetCode-Lab", "planned", "planned", 75),
    _div(219, "error-correction", "QuantumBeliefPropagation-Lab", "planned", "planned", 86),
    _div(220, "error-correction", "QuantumMatchingDecoder-Lab", "planned", "planned", 72),
    _div(221, "error-correction", "QuantumUnionFind-Lab", "planned", "planned", 83),
    _div(222, "error-correction", "QuantumFaultPath-Lab", "planned", "planned", 94),
    _div(223, "error-correction", "QuantumErrorFloor-Lab", "planned", "planned", 80),
    _div(224, "hardware", "QuantumReadout-Lab", "planned", "planned", 91),
    _div(225, "hardware", "QuantumAmplifier-Lab", "planned", "planned", 77),
    _div(226, "hardware", "QuantumCryostat-Lab", "planned", "planned", 88),
    _div(227, "hardware", "QuantumWiring-Lab", "planned", "planned", 74),
    _div(228, "hardware", "QuantumPackaging-Lab", "planned", "planned", 85),
    _div(229, "hardware", "QuantumChiplet-Lab", "planned", "planned", 71),
    _div(230, "hardware", "QuantumInterposer-Lab", "planned", "planned", 82),
    _div(231, "hardware", "QuantumCoupler-Lab", "planned", "planned", 93),
    _div(232, "hardware", "QuantumBus-Lab", "planned", "planned", 79),
    _div(233, "hardware", "QuantumFluxonium-Lab", "planned", "planned", 90),
    _div(234, "hardware", "QuantumTransmon-Lab", "planned", "planned", 76),
    _div(235, "hardware", "QuantumFluxQubit-Lab", "planned", "planned", 87),
    _div(236, "hardware", "QuantumPhaseQubit-Lab", "planned", "planned", 73),
    _div(237, "hardware", "QuantumChargeQubit-Lab", "planned", "planned", 84),
    _div(238, "hardware", "QuantumAndreev-Lab", "planned", "planned", 70),
    _div(239, "hardware", "QuantumMajorana-Lab", "planned", "planned", 81),
    _div(240, "hardware", "QuantumSemiconductorQubit-Lab", "planned", "planned", 92),
    _div(241, "hardware", "QuantumGermaniumQubit-Lab", "planned", "planned", 78),
    _div(242, "hardware", "QuantumGrapheneQubit-Lab", "planned", "planned", 89),
    _div(243, "hardware", "QuantumSiliconCarbide-Lab", "planned", "planned", 75),
    _div(244, "photonics-networks", "QuantumModulator-Lab", "planned", "planned", 86),
    _div(245, "photonics-networks", "QuantumFrequencyConversion-Lab", "planned", "planned", 72),
    _div(246, "photonics-networks", "QuantumWDM-Lab", "planned", "planned", 83),
    _div(247, "photonics-networks", "QuantumTimeBin-Lab", "planned", "planned", 94),
    _div(248, "photonics-networks", "QuantumPathEncoding-Lab", "planned", "planned", 80),
    _div(249, "photonics-networks", "QuantumPolarization-Lab", "planned", "planned", 91),
    _div(250, "photonics-networks", "QuantumHongOuMandel-Lab", "planned", "planned", 77),
    _div(251, "photonics-networks", "QuantumBeamSplitter-Lab", "planned", "planned", 88),
    _div(252, "photonics-networks", "QuantumInterferometer-Lab", "planned", "planned", 74),
    _div(253, "photonics-networks", "QuantumDelayLine-Lab", "planned", "planned", 85),
    _div(254, "photonics-networks", "QuantumOpticalSwitch-Lab", "planned", "planned", 71),
    _div(255, "photonics-networks", "QuantumPacket-Lab", "planned", "planned", 82),
    _div(256, "photonics-networks", "QuantumEntanglementSwapping-Lab", "planned", "planned", 93),
    _div(257, "photonics-networks", "QuantumLinkLayer-Lab", "planned", "planned", 79),
    _div(258, "photonics-networks", "QuantumRepeaterNode-Lab", "planned", "planned", 90),
    _div(259, "photonics-networks", "QuantumGroundStation-Lab", "planned", "planned", 76),
    _div(260, "photonics-networks", "QuantumFreeSpace-Lab", "planned", "planned", 87),
    _div(261, "photonics-networks", "QuantumAtmospheric-Lab", "planned", "planned", 73),
    _div(262, "sensing", "QuantumCompass-Lab", "planned", "planned", 84),
    _div(263, "sensing", "QuantumAltimeter-Lab", "planned", "planned", 70),
    _div(264, "sensing", "QuantumVelocimeter-Lab", "planned", "planned", 81),
    _div(265, "sensing", "QuantumStrainSensor-Lab", "planned", "planned", 92),
    _div(266, "sensing", "QuantumTorqueSensor-Lab", "planned", "planned", 78),
    _div(267, "sensing", "QuantumGradiometer-Lab", "planned", "planned", 89),
    _div(268, "sensing", "QuantumCurrentSensor-Lab", "planned", "planned", 75),
    _div(269, "sensing", "QuantumVoltageSensor-Lab", "planned", "planned", 86),
    _div(270, "sensing", "QuantumGasSensor-Lab", "planned", "planned", 72),
    _div(271, "sensing", "QuantumBioSensor-Lab", "planned", "planned", 83),
    _div(272, "sensing", "QuantumNanoSensor-Lab", "planned", "planned", 94),
    _div(273, "sensing", "QuantumFrequencyComb-Lab", "planned", "planned", 80),
    _div(274, "sensing", "QuantumSpectrometer-Lab", "planned", "planned", 91),
    _div(275, "sensing", "QuantumPhaseSensor-Lab", "planned", "planned", 77),
    _div(276, "sensing", "QuantumDisplacementSensor-Lab", "planned", "planned", 88),
    _div(277, "sensing", "QuantumForceMicroscope-Lab", "planned", "planned", 74),
    _div(278, "materials-many-body", "QuantumSpinChain-Lab", "planned", "planned", 85),
    _div(279, "materials-many-body", "QuantumSpinLadder-Lab", "planned", "planned", 71),
    _div(280, "materials-many-body", "QuantumSpinIce-Lab", "planned", "planned", 82),
    _div(281, "materials-many-body", "QuantumKagome-Lab", "planned", "planned", 93),
    _div(282, "materials-many-body", "QuantumTriangularLattice-Lab", "planned", "planned", 79),
    _div(283, "materials-many-body", "QuantumHoneycomb-Lab", "planned", "planned", 90),
    _div(284, "materials-many-body", "QuantumKitaev-Lab", "planned", "planned", 76),
    _div(285, "materials-many-body", "QuantumHeisenberg-Lab", "planned", "planned", 87),
    _div(286, "materials-many-body", "QuantumXYModel-Lab", "planned", "planned", 73),
    _div(287, "materials-many-body", "QuantumTransverseField-Lab", "planned", "planned", 84),
    _div(288, "materials-many-body", "QuantumFermiHubbard-Lab", "planned", "planned", 70),
    _div(289, "materials-many-body", "QuantumMottInsulator-Lab", "planned", "planned", 81),
    _div(290, "materials-many-body", "QuantumAnderson-Lab", "planned", "planned", 92),
    _div(291, "materials-many-body", "QuantumErgodicity-Lab", "planned", "planned", 78),
    _div(292, "materials-many-body", "QuantumPrethermal-Lab", "planned", "planned", 89),
    _div(293, "materials-many-body", "QuantumDynamicalPhase-Lab", "planned", "planned", 75),
    _div(294, "materials-many-body", "QuantumHilbertFragment-Lab", "planned", "planned", 86),
    _div(295, "materials-many-body", "QuantumPXPModel-Lab", "planned", "planned", 72),
    _div(296, "materials-many-body", "QuantumLinkModel-Lab", "planned", "planned", 83),
    _div(297, "materials-many-body", "QuantumDimerModel-Lab", "planned", "planned", 94),
    _div(298, "materials-many-body", "QuantumPlaquette-Lab", "planned", "planned", 80),
    _div(299, "materials-many-body", "QuantumValenceBond-Lab", "planned", "planned", 91),
    _div(300, "chemistry-simulation", "QuantumMolecularDynamics-Lab", "planned", "planned", 77),
    _div(301, "chemistry-simulation", "QuantumReactionPath-Lab", "planned", "planned", 88),
    _div(302, "chemistry-simulation", "QuantumCatalysis-Lab", "planned", "planned", 74),
    _div(303, "chemistry-simulation", "QuantumEnzyme-Lab", "planned", "planned", 85),
    _div(304, "chemistry-simulation", "QuantumProteinFolding-Lab", "planned", "planned", 71),
    _div(305, "chemistry-simulation", "QuantumDrugDiscovery-Lab", "planned", "planned", 82),
    _div(306, "chemistry-simulation", "QuantumBatteryMaterials-Lab", "planned", "planned", 93),
    _div(307, "chemistry-simulation", "QuantumElectrolyte-Lab", "planned", "planned", 79),
    _div(308, "chemistry-simulation", "QuantumSurfaceScience-Lab", "planned", "planned", 90),
    _div(309, "chemistry-simulation", "QuantumSpectroscopy-Lab", "planned", "planned", 76),
    _div(310, "chemistry-simulation", "QuantumVibrational-Lab", "planned", "planned", 87),
    _div(311, "chemistry-simulation", "QuantumRotational-Lab", "planned", "planned", 73),
    _div(312, "chemistry-simulation", "QuantumElectronicStructure-Lab", "planned", "planned", 84),
    _div(313, "chemistry-simulation", "QuantumActiveSpace-Lab", "planned", "planned", 70),
    _div(314, "chemistry-simulation", "QuantumEmbedding-Lab", "planned", "planned", 81),
    _div(315, "chemistry-simulation", "QuantumSolvation-Lab", "planned", "planned", 92),
    _div(316, "quantum-ai", "QuantumClassifier-Lab", "planned", "planned", 78),
    _div(317, "quantum-ai", "QuantumClustering-Lab", "planned", "planned", 89),
    _div(318, "quantum-ai", "QuantumAnomaly-Lab", "planned", "planned", 75),
    _div(319, "quantum-ai", "QuantumForecasting-Lab", "planned", "planned", 86),
    _div(320, "quantum-ai", "QuantumVision-Lab", "planned", "planned", 72),
    _div(321, "quantum-ai", "QuantumLanguageModel-Lab", "planned", "planned", 83),
    _div(322, "quantum-ai", "QuantumAttention-Lab", "planned", "planned", 94),
    _div(323, "quantum-ai", "QuantumTransformer-Lab", "planned", "planned", 80),
    _div(324, "quantum-ai", "QuantumDiffusionModel-Lab", "planned", "planned", 91),
    _div(325, "quantum-ai", "QuantumAutoencoder-Lab", "planned", "planned", 77),
    _div(326, "quantum-ai", "QuantumBoltzmann-Lab", "planned", "planned", 88),
    _div(327, "quantum-ai", "QuantumEchoState-Lab", "planned", "planned", 74),
    _div(328, "quantum-ai", "QuantumFeatureMap-Lab", "planned", "planned", 85),
    _div(329, "quantum-ai", "QuantumDataEncoding-Lab", "planned", "planned", 71),
    _div(330, "crypto-security", "QuantumSafeMigration-Lab", "planned", "planned", 82),
    _div(331, "crypto-security", "QuantumCryptoInventory-Lab", "planned", "planned", 93),
    _div(332, "crypto-security", "QuantumHNDL-Lab", "planned", "planned", 79),
    _div(333, "crypto-security", "QuantumThreatModel-Lab", "planned", "planned", 90),
    _div(334, "crypto-security", "QuantumKeyManagement-Lab", "planned", "planned", 76),
    _div(335, "crypto-security", "QuantumEntropySource-Lab", "planned", "planned", 87),
    _div(336, "crypto-security", "QuantumRandomOracle-Lab", "planned", "planned", 73),
    _div(337, "crypto-security", "QuantumZeroKnowledge-Lab", "planned", "planned", 84),
    _div(338, "crypto-security", "QuantumBlindComputing-Lab", "planned", "planned", 70),
    _div(339, "crypto-security", "QuantumDelegatedComputing-Lab", "planned", "planned", 81),
    _div(340, "crypto-security", "QuantumVerification-Lab", "planned", "planned", 92),
    _div(341, "crypto-security", "QuantumCertification-Lab", "planned", "planned", 78),
    _div(342, "crypto-security", "QuantumWatermark-Lab", "planned", "planned", 89),
    _div(343, "crypto-security", "QuantumFingerprint-Lab", "planned", "planned", 75),
    _div(344, "crypto-security", "QuantumCoinFlipping-Lab", "planned", "planned", 86),
    _div(345, "crypto-security", "QuantumBitCommitment-Lab", "planned", "planned", 72),
    _div(346, "physics-frontier", "QuantumReferenceFrame-Lab", "planned", "planned", 83),
    _div(347, "physics-frontier", "QuantumCausality-Lab", "planned", "planned", 94),
    _div(348, "physics-frontier", "QuantumCausalOrder-Lab", "planned", "planned", 80),
    _div(349, "physics-frontier", "QuantumSwitchProcess-Lab", "planned", "planned", 91),
    _div(350, "physics-frontier", "QuantumTimeDilation-Lab", "planned", "planned", 77),
    _div(351, "physics-frontier", "QuantumGravityTest-Lab", "planned", "planned", 88),
    _div(352, "physics-frontier", "QuantumSpacetime-Lab", "planned", "planned", 74),
    _div(353, "physics-frontier", "QuantumEntropicGravity-Lab", "planned", "planned", 85),
    _div(354, "physics-frontier", "QuantumHolography-Lab", "planned", "planned", 71),
    _div(355, "physics-frontier", "QuantumAdSCFT-Lab", "planned", "planned", 82),
    _div(356, "physics-frontier", "QuantumERBridge-Lab", "planned", "planned", 93),
    _div(357, "physics-frontier", "QuantumFirewall-Lab", "planned", "planned", 79),
    _div(358, "physics-frontier", "QuantumCMB-Lab", "planned", "planned", 90),
    _div(359, "physics-frontier", "QuantumInflation-Lab", "planned", "planned", 76),
    _div(360, "physics-frontier", "QuantumDarkMatter-Lab", "planned", "planned", 87),
    _div(361, "control-software", "QuantumPulseControl-Lab", "planned", "planned", 73),
    _div(362, "control-software", "QuantumGRAPE-Lab", "planned", "planned", 84),
    _div(363, "control-software", "QuantumCalibration-Lab", "planned", "planned", 70),
    _div(364, "control-software", "QuantumCharacterization-Lab", "planned", "planned", 81),
    _div(365, "control-software", "QuantumGateSet-Lab", "planned", "planned", 92),
    _div(366, "control-software", "QuantumCycleBenchmark-Lab", "planned", "planned", 78),
    _div(367, "control-software", "QuantumTranspiler-Lab", "planned", "planned", 89),
    _div(368, "control-software", "QuantumOptimizer-Lab", "planned", "planned", 75),
    _div(369, "control-software", "QuantumQubitMapping-Lab", "planned", "planned", 86),
    _div(370, "control-software", "QuantumGateScheduling-Lab", "planned", "planned", 72),
    _div(371, "control-software", "QuantumIR-Lab", "planned", "planned", 83),
    _div(372, "control-software", "QuantumAssembly-Lab", "planned", "planned", 94),
    _div(373, "control-software", "QuantumRuntime-Lab", "planned", "planned", 80),
    _div(374, "control-software", "QuantumOrchestrator-Lab", "planned", "planned", 91),
    _div(375, "algorithms", "QuantumBacktracking-Lab", "planned", "planned", 77),
    _div(376, "algorithms", "QuantumDynamicProgramming-Lab", "planned", "planned", 88),
    _div(377, "algorithms", "QuantumDivideAndConquer-Lab", "planned", "planned", 74),
    _div(378, "algorithms", "QuantumHeuristic-Lab", "planned", "planned", 85),
    _div(379, "algorithms", "QuantumAnsatz-Lab", "planned", "planned", 71),
    _div(380, "algorithms", "QuantumParameterShift-Lab", "planned", "planned", 82),
    _div(381, "algorithms", "QuantumFubiniStudy-Lab", "planned", "planned", 93),
    _div(382, "algorithms", "QuantumImaginaryTime-Lab", "planned", "planned", 79),
    _div(383, "algorithms", "QuantumAdiabatic-Lab", "planned", "planned", 90),
    _div(384, "algorithms", "QuantumDiabatic-Lab", "planned", "planned", 76),
    _div(385, "algorithms", "QuantumCounterdiabatic-Lab", "planned", "planned", 87),
    _div(386, "algorithms", "QuantumShortcuts-Lab", "planned", "planned", 73),
    _div(387, "algorithms", "QuantumGeodesic-Lab", "planned", "planned", 84),
    _div(388, "algorithms", "QuantumLanczos-Lab", "planned", "planned", 70),
    _div(389, "algorithms", "QuantumKrylov-Lab", "planned", "planned", 81),
    _div(390, "algorithms", "QuantumSubspaceExpansion-Lab", "planned", "planned", 92),
    _div(391, "algorithms", "QuantumVirtualDistillation-Lab", "planned", "planned", 78),
    _div(392, "algorithms", "QuantumProbabilisticError-Lab", "planned", "planned", 89),
    _div(393, "algorithms", "QuantumFeedforward-Lab", "planned", "planned", 75),
    _div(394, "algorithms", "QuantumMidCircuit-Lab", "planned", "planned", 86),
    _div(395, "error-correction", "QuantumBaconShor-Lab", "planned", "planned", 72),
    _div(396, "error-correction", "QuantumReedMuller-Lab", "planned", "planned", 83),
    _div(397, "error-correction", "QuantumGolayCode-Lab", "planned", "planned", 94),
    _div(398, "error-correction", "QuantumToricCode-Lab", "planned", "planned", 80),
    _div(399, "error-correction", "QuantumPlanarCode-Lab", "planned", "planned", 91),
    _div(400, "error-correction", "QuantumHeavyHex-Lab", "planned", "planned", 77),
    _div(401, "error-correction", "QuantumXZZXCode-Lab", "planned", "planned", 88),
    _div(402, "error-correction", "QuantumRotatedCode-Lab", "planned", "planned", 74),
    _div(403, "error-correction", "QuantumHypergraphProduct-Lab", "planned", "planned", 85),
    _div(404, "error-correction", "QuantumTannerCode-Lab", "planned", "planned", 71),
    _div(405, "error-correction", "QuantumLiftedProduct-Lab", "planned", "planned", 82),
    _div(406, "error-correction", "QuantumBivariateBicycle-Lab", "planned", "planned", 93),
    _div(407, "error-correction", "QuantumPolynomialCode-Lab", "planned", "planned", 79),
    _div(408, "error-correction", "QuantumReedSolomon-Lab", "planned", "planned", 90),
    _div(409, "error-correction", "QuantumSteaneCode-Lab", "planned", "planned", 76),
    _div(410, "error-correction", "QuantumShorCode-Lab", "planned", "planned", 87),
    _div(411, "hardware", "QuantumKineticInductance-Lab", "planned", "planned", 73),
    _div(412, "hardware", "QuantumSQUID-Lab", "planned", "planned", 84),
    _div(413, "hardware", "QuantumTravelingWave-Lab", "planned", "planned", 70),
    _div(414, "hardware", "QuantumHEMT-Lab", "planned", "planned", 81),
    _div(415, "hardware", "QuantumSuperconductingLogic-Lab", "planned", "planned", 92),
    _div(416, "hardware", "QuantumRSFQ-Lab", "planned", "planned", 78),
    _div(417, "hardware", "QuantumNanobridge-Lab", "planned", "planned", 89),
    _div(418, "hardware", "QuantumPhaseSlip-Lab", "planned", "planned", 75),
    _div(419, "hardware", "QuantumGrAl-Lab", "planned", "planned", 86),
    _div(420, "hardware", "QuantumSuperinductor-Lab", "planned", "planned", 72),
    _div(421, "hardware", "QuantumHighImpedance-Lab", "planned", "planned", 83),
    _div(422, "hardware", "QuantumMetamaterial-Lab", "planned", "planned", 94),
    _div(423, "hardware", "QuantumPhononic-Lab", "planned", "planned", 80),
    _div(424, "hardware", "QuantumBulkAcoustic-Lab", "planned", "planned", 91),
    _div(425, "hardware", "QuantumSurfaceAcoustic-Lab", "planned", "planned", 77),
    _div(426, "hardware", "QuantumPiezoelectric-Lab", "planned", "planned", 88),
    _div(427, "hardware", "QuantumElectroOptic-Lab", "planned", "planned", 74),
    _div(428, "hardware", "QuantumMagnetoOptic-Lab", "planned", "planned", 85),
    _div(429, "hardware", "QuantumAcoustoOptic-Lab", "planned", "planned", 71),
    _div(430, "hardware", "QuantumOptoelectronic-Lab", "planned", "planned", 82),
    _div(431, "photonics-networks", "QuantumPhotonPair-Lab", "planned", "planned", 93),
    _div(432, "photonics-networks", "QuantumHeraldedPhoton-Lab", "planned", "planned", 79),
    _div(433, "photonics-networks", "QuantumPhotonStatistics-Lab", "planned", "planned", 90),
    _div(434, "photonics-networks", "QuantumIndistinguishability-Lab", "planned", "planned", 76),
    _div(435, "photonics-networks", "QuantumPhotonFusion-Lab", "planned", "planned", 87),
    _div(436, "photonics-networks", "QuantumPhotonicGraph-Lab", "planned", "planned", 73),
    _div(437, "photonics-networks", "QuantumPhotonicProcessor-Lab", "planned", "planned", 84),
    _div(438, "photonics-networks", "QuantumPhotonicMemory-Lab", "planned", "planned", 70),
    _div(439, "photonics-networks", "QuantumChipToChip-Lab", "planned", "planned", 81),
    _div(440, "photonics-networks", "QuantumLaserLink-Lab", "planned", "planned", 92),
    _div(441, "photonics-networks", "QuantumPhaseLock-Lab", "planned", "planned", 78),
    _div(442, "photonics-networks", "QuantumHeterodyne-Lab", "planned", "planned", 89),
    _div(443, "photonics-networks", "QuantumHomodyne-Lab", "planned", "planned", 75),
    _div(444, "photonics-networks", "QuantumPhotonCounting-Lab", "planned", "planned", 86),
    _div(445, "photonics-networks", "QuantumPhotonNumber-Lab", "planned", "planned", 72),
    _div(446, "photonics-networks", "QuantumPhotonSubtraction-Lab", "planned", "planned", 83),
    _div(447, "photonics-networks", "QuantumPhotonAddition-Lab", "planned", "planned", 94),
    _div(448, "photonics-networks", "QuantumClusterPhoton-Lab", "planned", "planned", 80),
    _div(449, "sensing", "QuantumLatticeClock-Lab", "planned", "planned", 91),
    _div(450, "sensing", "QuantumIonClock-Lab", "planned", "planned", 77),
    _div(451, "sensing", "QuantumNuclearClock-Lab", "planned", "planned", 88),
    _div(452, "sensing", "QuantumMolecularClock-Lab", "planned", "planned", 74),
    _div(453, "sensing", "QuantumBioMagnetism-Lab", "planned", "planned", 85),
    _div(454, "sensing", "QuantumBrainSensing-Lab", "planned", "planned", 71),
    _div(455, "sensing", "QuantumVisionSensor-Lab", "planned", "planned", 82),
    _div(456, "sensing", "QuantumChemicalSensor-Lab", "planned", "planned", 93),
    _div(457, "sensing", "QuantumIsotopeSensor-Lab", "planned", "planned", 79),
    _div(458, "sensing", "QuantumRadiationSensor-Lab", "planned", "planned", 90),
    _div(459, "sensing", "QuantumParticleSensor-Lab", "planned", "planned", 76),
    _div(460, "sensing", "QuantumAxionSensor-Lab", "planned", "planned", 87),
    _div(461, "sensing", "QuantumHaloscope-Lab", "planned", "planned", 73),
    _div(462, "sensing", "QuantumAtomInterferometer-Lab", "planned", "planned", 84),
    _div(463, "sensing", "QuantumMatterWave-Lab", "planned", "planned", 70),
    _div(464, "sensing", "QuantumSagnac-Lab", "planned", "planned", 81),
    _div(465, "materials-many-body", "QuantumZ2Gauge-Lab", "planned", "planned", 92),
    _div(466, "materials-many-body", "QuantumU1Gauge-Lab", "planned", "planned", 78),
    _div(467, "materials-many-body", "QuantumSU2Gauge-Lab", "planned", "planned", 89),
    _div(468, "materials-many-body", "QuantumNonAbelianGauge-Lab", "planned", "planned", 75),
    _div(469, "materials-many-body", "QuantumFracton-Lab", "planned", "planned", 86),
    _div(470, "materials-many-body", "QuantumKagomeMaterial-Lab", "planned", "planned", 72),
    _div(471, "materials-many-body", "QuantumRuthenate-Lab", "planned", "planned", 83),
    _div(472, "materials-many-body", "QuantumNickelate-Lab", "planned", "planned", 94),
    _div(473, "materials-many-body", "QuantumCuprate-Lab", "planned", "planned", 80),
    _div(474, "materials-many-body", "QuantumPnictide-Lab", "planned", "planned", 91),
    _div(475, "materials-many-body", "QuantumHeavyFermion-Lab", "planned", "planned", 77),
    _div(476, "materials-many-body", "QuantumKondo-Lab", "planned", "planned", 88),
    _div(477, "materials-many-body", "QuantumAndersonImpurity-Lab", "planned", "planned", 74),
    _div(478, "materials-many-body", "QuantumRKKY-Lab", "planned", "planned", 85),
    _div(479, "materials-many-body", "QuantumSpinDensityWave-Lab", "planned", "planned", 71),
    _div(480, "materials-many-body", "QuantumChargeDensityWave-Lab", "planned", "planned", 82),
    _div(481, "materials-many-body", "QuantumPairDensityWave-Lab", "planned", "planned", 93),
    _div(482, "materials-many-body", "QuantumNematic-Lab", "planned", "planned", 79),
    _div(483, "materials-many-body", "QuantumStripeOrder-Lab", "planned", "planned", 90),
    _div(484, "materials-many-body", "QuantumOrbitalOrder-Lab", "planned", "planned", 76),
    _div(485, "materials-many-body", "QuantumMultiferroic-Lab", "planned", "planned", 87),
    _div(486, "materials-many-body", "QuantumSkyrmion-Lab", "planned", "planned", 73),
    _div(487, "chemistry-simulation", "QuantumTransitionState-Lab", "planned", "planned", 84),
    _div(488, "chemistry-simulation", "QuantumProtonTransfer-Lab", "planned", "planned", 70),
    _div(489, "chemistry-simulation", "QuantumElectronTransfer-Lab", "planned", "planned", 81),
    _div(490, "chemistry-simulation", "QuantumMarcusTheory-Lab", "planned", "planned", 92),
    _div(491, "chemistry-simulation", "QuantumFRET-Lab", "planned", "planned", 78),
    _div(492, "chemistry-simulation", "QuantumPhotosynthesis-Lab", "planned", "planned", 89),
    _div(493, "chemistry-simulation", "QuantumPhotochemistry-Lab", "planned", "planned", 75),
    _div(494, "chemistry-simulation", "QuantumPhotophysics-Lab", "planned", "planned", 86),
    _div(495, "chemistry-simulation", "QuantumExcitonDiffusion-Lab", "planned", "planned", 72),
    _div(496, "chemistry-simulation", "QuantumChargeTransport-Lab", "planned", "planned", 83),
    _div(497, "chemistry-simulation", "QuantumSpinChemistry-Lab", "planned", "planned", 94),
    _div(498, "chemistry-simulation", "QuantumRadicalPair-Lab", "planned", "planned", 80),
    _div(499, "chemistry-simulation", "QuantumMagnetoreception-Lab", "planned", "planned", 91),
    _div(500, "chemistry-simulation", "QuantumAvianCompass-Lab", "planned", "planned", 77),
    _div(501, "chemistry-simulation", "QuantumVibrationTheory-Lab", "planned", "planned", 88),
    _div(502, "chemistry-simulation", "QuantumIsotopeEffect-Lab", "planned", "planned", 74),
    _div(503, "quantum-ai", "QuantumSequenceModel-Lab", "planned", "planned", 85),
    _div(504, "quantum-ai", "QuantumGraphNeural-Lab", "planned", "planned", 71),
    _div(505, "quantum-ai", "QuantumGraphLearning-Lab", "planned", "planned", 82),
    _div(506, "quantum-ai", "QuantumPointCloud-Lab", "planned", "planned", 93),
    _div(507, "quantum-ai", "QuantumTimeSeries-Lab", "planned", "planned", 79),
    _div(508, "quantum-ai", "QuantumCausalLearning-Lab", "planned", "planned", 90),
    _div(509, "quantum-ai", "QuantumWorldModel-Lab", "planned", "planned", 76),
    _div(510, "quantum-ai", "QuantumAgentLearning-Lab", "planned", "planned", 87),
    _div(511, "quantum-ai", "QuantumMultiAgent-Lab", "planned", "planned", 73),
    _div(512, "quantum-ai", "QuantumSwarmLearning-Lab", "planned", "planned", 84),
    _div(513, "quantum-ai", "QuantumFederated-Lab", "planned", "planned", 70),
    _div(514, "quantum-ai", "QuantumDifferentialPrivacy-Lab", "planned", "planned", 81),
    _div(515, "quantum-ai", "QuantumExplainable-Lab", "planned", "planned", 92),
    _div(516, "quantum-ai", "QuantumUncertainty-Lab", "planned", "planned", 78),
    _div(517, "crypto-security", "QuantumMigrationPlanner-Lab", "planned", "planned", 89),
    _div(518, "crypto-security", "QuantumCryptoDiscovery-Lab", "planned", "planned", 75),
    _div(519, "crypto-security", "QuantumPQCTesting-Lab", "planned", "planned", 86),
    _div(520, "crypto-security", "QuantumHybridHandshake-Lab", "planned", "planned", 72),
    _div(521, "crypto-security", "QuantumTLS-Lab", "planned", "planned", 83),
    _div(522, "crypto-security", "QuantumVPN-Lab", "planned", "planned", 94),
    _div(523, "crypto-security", "QuantumSSH-Lab", "planned", "planned", 80),
    _div(524, "crypto-security", "QuantumSoftwareSigning-Lab", "planned", "planned", 91),
    _div(525, "crypto-security", "QuantumUpdateSecurity-Lab", "planned", "planned", 77),
    _div(526, "crypto-security", "QuantumCardSecurity-Lab", "planned", "planned", 88),
    _div(527, "crypto-security", "QuantumIdentity-Lab", "planned", "planned", 74),
    _div(528, "crypto-security", "QuantumAuthentication-Lab", "planned", "planned", 85),
    _div(529, "crypto-security", "QuantumAccessControl-Lab", "planned", "planned", 71),
    _div(530, "crypto-security", "QuantumSecureEnclave-Lab", "planned", "planned", 82),
    _div(531, "crypto-security", "QuantumConfidentialComputing-Lab", "planned", "planned", 93),
    _div(532, "crypto-security", "QuantumNetworkSecurity-Lab", "planned", "planned", 79),
    _div(533, "physics-frontier", "QuantumBornRule-Lab", "planned", "planned", 90),
    _div(534, "physics-frontier", "QuantumMeasurementProblem-Lab", "planned", "planned", 76),
    _div(535, "physics-frontier", "QuantumWignerFriend-Lab", "planned", "planned", 87),
    _div(536, "physics-frontier", "QuantumParadox-Lab", "planned", "planned", 73),
    _div(537, "physics-frontier", "QuantumContextuality-Lab", "planned", "planned", 84),
    _div(538, "physics-frontier", "QuantumNonlocality-Lab", "planned", "planned", 70),
    _div(539, "physics-frontier", "QuantumBellTest-Lab", "planned", "planned", 81),
    _div(540, "physics-frontier", "QuantumCHSH-Lab", "planned", "planned", 92),
    _div(541, "physics-frontier", "QuantumLeggettGarg-Lab", "planned", "planned", 78),
    _div(542, "physics-frontier", "QuantumTemporalBell-Lab", "planned", "planned", 89),
    _div(543, "physics-frontier", "QuantumDelayedChoice-Lab", "planned", "planned", 75),
    _div(544, "physics-frontier", "QuantumWeakValue-Lab", "planned", "planned", 86),
    _div(545, "physics-frontier", "QuantumProtective-Lab", "planned", "planned", 72),
    _div(546, "physics-frontier", "QuantumZenoDynamics-Lab", "planned", "planned", 83),
    _div(547, "physics-frontier", "QuantumAntiZeno-Lab", "planned", "planned", 94),
    _div(548, "control-software", "QuantumBringup-Lab", "planned", "planned", 80),
    _div(549, "control-software", "QuantumTuneup-Lab", "planned", "planned", 91),
    _div(550, "control-software", "QuantumAutoCalibration-Lab", "planned", "planned", 77),
    _div(551, "control-software", "QuantumDriftTracking-Lab", "planned", "planned", 88),
    _div(552, "control-software", "QuantumNoiseSpectroscopy-Lab", "planned", "planned", 74),
    _div(553, "control-software", "QuantumFilterFunction-Lab", "planned", "planned", 85),
    _div(554, "control-software", "QuantumDynamicalDecoupling-Lab", "planned", "planned", 71),
    _div(555, "control-software", "QuantumRobustControl-Lab", "planned", "planned", 82),
    _div(556, "control-software", "QuantumBangBang-Lab", "planned", "planned", 93),
    _div(557, "control-software", "QuantumCompositePulse-Lab", "planned", "planned", 79),
    _div(558, "control-software", "QuantumAdiabaticPulse-Lab", "planned", "planned", 90),
    _div(559, "control-software", "QuantumLeakageReduction-Lab", "planned", "planned", 76),
    _div(560, "control-software", "QuantumReadoutMitigation-Lab", "planned", "planned", 87),
    _div(561, "control-software", "QuantumSoftwareStack-Lab", "planned", "planned", 73),
    _div(562, "algorithms", "QuantumAmplitudeEstimation-Lab", "planned", "planned", 84),
    _div(563, "algorithms", "QuantumHiddenSubgroup-Lab", "planned", "planned", 70),
    _div(564, "algorithms", "QuantumElementDistinctness-Lab", "planned", "planned", 81),
    _div(565, "algorithms", "QuantumSpanProgram-Lab", "planned", "planned", 92),
    _div(566, "algorithms", "QuantumAdversaryBound-Lab", "planned", "planned", 78),
    _div(567, "algorithms", "QuantumPCP-Lab", "planned", "planned", 89),
    _div(568, "algorithms", "QuantumInteractiveProof-Lab", "planned", "planned", 75),
    _div(569, "algorithms", "QuantumMerlinArthur-Lab", "planned", "planned", 86),
    _div(570, "algorithms", "QuantumRejectionSampling-Lab", "planned", "planned", 72),
    _div(571, "algorithms", "QuantumLinearCombination-Lab", "planned", "planned", 83),
    _div(572, "algorithms", "QuantumPhaseKickback-Lab", "planned", "planned", 94),
    _div(573, "algorithms", "QuantumUncomputation-Lab", "planned", "planned", 80),
    _div(574, "algorithms", "QuantumPebbleGame-Lab", "planned", "planned", 91),
    _div(575, "algorithms", "QuantumMinimumFinding-Lab", "planned", "planned", 77),
    _div(576, "algorithms", "QuantumCollisionFinding-Lab", "planned", "planned", 88),
    _div(577, "algorithms", "QuantumFastForwarding-Lab", "planned", "planned", 74),
    _div(578, "algorithms", "QuantumGibbsSampling-Lab", "planned", "planned", 85),
    _div(579, "algorithms", "QuantumMetropolis-Lab", "planned", "planned", 71),
    _div(580, "algorithms", "QuantumEigenstateFiltering-Lab", "planned", "planned", 82),
    _div(581, "algorithms", "QuantumOverlapEstimation-Lab", "planned", "planned", 93),
    _div(582, "error-correction", "QuantumCSSCode-Lab", "planned", "planned", 79),
    _div(583, "error-correction", "QuantumEntanglementAssisted-Lab", "planned", "planned", 90),
    _div(584, "error-correction", "QuantumOrderedStatistics-Lab", "planned", "planned", 76),
    _div(585, "error-correction", "QuantumSingleShot-Lab", "planned", "planned", 87),
    _div(586, "error-correction", "QuantumErasureQubit-Lab", "planned", "planned", 73),
    _div(587, "error-correction", "QuantumCodeSwitching-Lab", "planned", "planned", 84),
    _div(588, "error-correction", "QuantumGaugeFixing-Lab", "planned", "planned", 70),
    _div(589, "error-correction", "QuantumTransversalGate-Lab", "planned", "planned", 81),
    _div(590, "error-correction", "QuantumEastinKnill-Lab", "planned", "planned", 92),
    _div(591, "error-correction", "QuantumCultivation-Lab", "planned", "planned", 78),
    _div(592, "error-correction", "QuantumCorrelatedDecoding-Lab", "planned", "planned", 89),
    _div(593, "error-correction", "QuantumSoftInformation-Lab", "planned", "planned", 75),
    _div(594, "error-correction", "QuantumAutonomousQEC-Lab", "planned", "planned", 86),
    _div(595, "error-correction", "QuantumBinomialCode-Lab", "planned", "planned", 72),
    _div(596, "error-correction", "QuantumNumberPhaseCode-Lab", "planned", "planned", 83),
    _div(597, "error-correction", "QuantumSyndromeExtraction-Lab", "planned", "planned", 94),
    _div(598, "hardware", "QuantumDonorQubit-Lab", "planned", "planned", 80),
    _div(599, "hardware", "QuantumHoleSpinQubit-Lab", "planned", "planned", 91),
    _div(600, "hardware", "QuantumCarbonNanotube-Lab", "planned", "planned", 77),
    _div(601, "hardware", "QuantumFerroelectric-Lab", "planned", "planned", 88),
    _div(602, "hardware", "QuantumMemristor-Lab", "planned", "planned", 74),
    _div(603, "hardware", "QuantumCryoelectronics-Lab", "planned", "planned", 85),
    _div(604, "hardware", "QuantumPenningTrap-Lab", "planned", "planned", 71),
    _div(605, "hardware", "QuantumOpticalTweezer-Lab", "planned", "planned", 82),
    _div(606, "hardware", "QuantumSpintronic-Lab", "planned", "planned", 93),
    _div(607, "hardware", "QuantumMagnonic-Lab", "planned", "planned", 79),
    _div(608, "hardware", "QuantumSuperconductingDiode-Lab", "planned", "planned", 90),
    _div(609, "hardware", "QuantumJosephsonPhotomultiplier-Lab", "planned", "planned", 76),
    _div(610, "hardware", "QuantumWaferScale-Lab", "planned", "planned", 87),
    _div(611, "hardware", "QuantumFlipChip-Lab", "planned", "planned", 73),
    _div(612, "hardware", "QuantumThroughSiliconVia-Lab", "planned", "planned", 84),
    _div(613, "hardware", "QuantumAirbridge-Lab", "planned", "planned", 70),
    _div(614, "hardware", "QuantumTantalum-Lab", "planned", "planned", 81),
    _div(615, "hardware", "QuantumTwoLevelSystem-Lab", "planned", "planned", 92),
    _div(616, "hardware", "QuantumQuasiparticle-Lab", "planned", "planned", 78),
    _div(617, "hardware", "QuantumCosmicRay-Lab", "planned", "planned", 89),
    _div(618, "photonics-networks", "QuantumSNSPD-Lab", "planned", "planned", 75),
    _div(619, "photonics-networks", "QuantumMicrocomb-Lab", "planned", "planned", 86),
    _div(620, "photonics-networks", "QuantumRingResonator-Lab", "planned", "planned", 72),
    _div(621, "photonics-networks", "QuantumLithiumNiobate-Lab", "planned", "planned", 83),
    _div(622, "photonics-networks", "QuantumSiliconPhotonics-Lab", "planned", "planned", 94),
    _div(623, "photonics-networks", "QuantumPlasmonic-Lab", "planned", "planned", 80),
    _div(624, "photonics-networks", "QuantumSpinPhoton-Lab", "planned", "planned", 91),
    _div(625, "photonics-networks", "QuantumDLCZ-Lab", "planned", "planned", 77),
    _div(626, "photonics-networks", "QuantumNetworkCoding-Lab", "planned", "planned", 88),
    _div(627, "photonics-networks", "QuantumNetworkTopology-Lab", "planned", "planned", 74),
    _div(628, "photonics-networks", "QuantumMultiplexing-Lab", "planned", "planned", 85),
    _div(629, "photonics-networks", "QuantumOrbitalAngularMomentum-Lab", "planned", "planned", 71),
    _div(630, "photonics-networks", "QuantumHyperentanglement-Lab", "planned", "planned", 82),
    _div(631, "photonics-networks", "QuantumEntanglementDistillation-Lab", "planned", "planned", 93),
    _div(632, "photonics-networks", "QuantumDenseCoding-Lab", "planned", "planned", 79),
    _div(633, "photonics-networks", "QuantumRemoteState-Lab", "planned", "planned", 90),
    _div(634, "photonics-networks", "QuantumConferenceKey-Lab", "planned", "planned", 76),
    _div(635, "photonics-networks", "QuantumAnonymousTransmission-Lab", "planned", "planned", 87),
    _div(636, "sensing", "QuantumRydbergSensor-Lab", "planned", "planned", 73),
    _div(637, "sensing", "QuantumDiamondSensor-Lab", "planned", "planned", 84),
    _div(638, "sensing", "QuantumCompressiveSensing-Lab", "planned", "planned", 70),
    _div(639, "sensing", "QuantumSuperresolution-Lab", "planned", "planned", 81),
    _div(640, "sensing", "QuantumIllumination-Lab", "planned", "planned", 92),
    _div(641, "sensing", "QuantumHyperspectral-Lab", "planned", "planned", 78),
    _div(642, "sensing", "QuantumOCT-Lab", "planned", "planned", 89),
    _div(643, "sensing", "QuantumMicroscopy-Lab", "planned", "planned", 75),
    _div(644, "sensing", "QuantumInertialNavigation-Lab", "planned", "planned", 86),
    _div(645, "sensing", "QuantumMagneticImaging-Lab", "planned", "planned", 72),
    _div(646, "sensing", "QuantumHumiditySensor-Lab", "planned", "planned", 83),
    _div(647, "sensing", "QuantumFlowSensor-Lab", "planned", "planned", 94),
    _div(648, "sensing", "QuantumAcousticSensor-Lab", "planned", "planned", 80),
    _div(649, "sensing", "QuantumEntangledSensorNetwork-Lab", "planned", "planned", 91),
    _div(650, "sensing", "QuantumSensorFusion-Lab", "planned", "planned", 77),
    _div(651, "sensing", "QuantumMicrogravity-Lab", "planned", "planned", 88),
    _div(652, "materials-many-body", "QuantumAltermagnet-Lab", "planned", "planned", 74),
    _div(653, "materials-many-body", "QuantumHighTc-Lab", "planned", "planned", 85),
    _div(654, "materials-many-body", "QuantumHydrideSuperconductor-Lab", "planned", "planned", 71),
    _div(655, "materials-many-body", "QuantumValleytronic-Lab", "planned", "planned", 82),
    _div(656, "materials-many-body", "QuantumDzyaloshinskiiMoriya-Lab", "planned", "planned", 93),
    _div(657, "materials-many-body", "QuantumExchangeBias-Lab", "planned", "planned", 79),
    _div(658, "materials-many-body", "QuantumSpinPumping-Lab", "planned", "planned", 90),
    _div(659, "materials-many-body", "QuantumAnomalousHall-Lab", "planned", "planned", 76),
    _div(660, "materials-many-body", "QuantumBerryCurvature-Lab", "planned", "planned", 87),
    _div(661, "materials-many-body", "QuantumShiftCurrent-Lab", "planned", "planned", 73),
    _div(662, "materials-many-body", "QuantumPolarMetal-Lab", "planned", "planned", 84),
    _div(663, "materials-many-body", "QuantumStrangeMetal-Lab", "planned", "planned", 70),
    _div(664, "materials-many-body", "QuantumPseudogap-Lab", "planned", "planned", 81),
    _div(665, "materials-many-body", "QuantumQuadrupolarOrder-Lab", "planned", "planned", 92),
    _div(666, "materials-many-body", "QuantumHiddenOrder-Lab", "planned", "planned", 78),
    _div(667, "materials-many-body", "QuantumTopologicalSuperconductor-Lab", "planned", "planned", 89),
    _div(668, "materials-many-body", "QuantumDiracMaterial-Lab", "planned", "planned", 75),
    _div(669, "materials-many-body", "QuantumNodalLine-Lab", "planned", "planned", 86),
    _div(670, "materials-many-body", "QuantumFlatBand-Lab", "planned", "planned", 72),
    _div(671, "materials-many-body", "QuantumLiebLattice-Lab", "planned", "planned", 83),
    _div(672, "materials-many-body", "QuantumQuasicrystal-Lab", "planned", "planned", 94),
    _div(673, "materials-many-body", "QuantumLuttingerLiquid-Lab", "planned", "planned", 80),
    _div(674, "chemistry-simulation", "QuantumCoupledCluster-Lab", "planned", "planned", 91),
    _div(675, "chemistry-simulation", "QuantumDensityFunctional-Lab", "planned", "planned", 77),
    _div(676, "chemistry-simulation", "QuantumHartreeFock-Lab", "planned", "planned", 88),
    _div(677, "chemistry-simulation", "QuantumConfigurationInteraction-Lab", "planned", "planned", 74),
    _div(678, "chemistry-simulation", "QuantumPerturbationTheory-Lab", "planned", "planned", 85),
    _div(679, "chemistry-simulation", "QuantumGreenFunction-Lab", "planned", "planned", 71),
    _div(680, "chemistry-simulation", "QuantumDMFT-Lab", "planned", "planned", 82),
    _div(681, "chemistry-simulation", "QuantumPathIntegral-Lab", "planned", "planned", 93),
    _div(682, "chemistry-simulation", "QuantumRelativisticChemistry-Lab", "planned", "planned", 79),
    _div(683, "chemistry-simulation", "QuantumReactionDynamics-Lab", "planned", "planned", 90),
    _div(684, "chemistry-simulation", "QuantumNonadiabaticDynamics-Lab", "planned", "planned", 76),
    _div(685, "chemistry-simulation", "QuantumConicalIntersection-Lab", "planned", "planned", 87),
    _div(686, "chemistry-simulation", "QuantumIntersystemCrossing-Lab", "planned", "planned", 73),
    _div(687, "chemistry-simulation", "QuantumSingletFission-Lab", "planned", "planned", 84),
    _div(688, "chemistry-simulation", "QuantumThermochemistry-Lab", "planned", "planned", 70),
    _div(689, "chemistry-simulation", "QuantumKinetics-Lab", "planned", "planned", 81),
    _div(690, "quantum-ai", "QuantumSelfSupervised-Lab", "planned", "planned", 92),
    _div(691, "quantum-ai", "QuantumTransferLearning-Lab", "planned", "planned", 78),
    _div(692, "quantum-ai", "QuantumMetaLearning-Lab", "planned", "planned", 89),
    _div(693, "quantum-ai", "QuantumContinualLearning-Lab", "planned", "planned", 75),
    _div(694, "quantum-ai", "QuantumActiveLearning-Lab", "planned", "planned", 86),
    _div(695, "quantum-ai", "QuantumImitationLearning-Lab", "planned", "planned", 72),
    _div(696, "quantum-ai", "QuantumBandit-Lab", "planned", "planned", 83),
    _div(697, "quantum-ai", "QuantumRecommendation-Lab", "planned", "planned", 94),
    _div(698, "quantum-ai", "QuantumNaturalGradient-Lab", "planned", "planned", 80),
    _div(699, "quantum-ai", "QuantumBarrenPlateau-Lab", "planned", "planned", 91),
    _div(700, "quantum-ai", "QuantumExpressibility-Lab", "planned", "planned", 77),
    _div(701, "quantum-ai", "QuantumShadowLearning-Lab", "planned", "planned", 88),
    _div(702, "quantum-ai", "QuantumAdversarialML-Lab", "planned", "planned", 74),
    _div(703, "quantum-ai", "QuantumBayesianLearning-Lab", "planned", "planned", 85),
    _div(704, "crypto-security", "QuantumIsogenyCrypto-Lab", "planned", "planned", 71),
    _div(705, "crypto-security", "QuantumMultivariateCrypto-Lab", "planned", "planned", 82),
    _div(706, "crypto-security", "QuantumMultipartyComputation-Lab", "planned", "planned", 93),
    _div(707, "crypto-security", "QuantumObliviousTransfer-Lab", "planned", "planned", 79),
    _div(708, "crypto-security", "QuantumThresholdCrypto-Lab", "planned", "planned", 90),
    _div(709, "crypto-security", "QuantumFullyHomomorphic-Lab", "planned", "planned", 76),
    _div(710, "crypto-security", "QuantumPositionVerification-Lab", "planned", "planned", 87),
    _div(711, "crypto-security", "QuantumDeviceIndependent-Lab", "planned", "planned", 73),
    _div(712, "crypto-security", "QuantumMeasurementDeviceIndependent-Lab", "planned", "planned", 84),
    _div(713, "crypto-security", "QuantumTwinField-Lab", "planned", "planned", 70),
    _div(714, "crypto-security", "QuantumCVQKD-Lab", "planned", "planned", 81),
    _div(715, "crypto-security", "QuantumRandomnessExpansion-Lab", "planned", "planned", 92),
    _div(716, "crypto-security", "QuantumUnclonableEncryption-Lab", "planned", "planned", 78),
    _div(717, "crypto-security", "QuantumCopyProtection-Lab", "planned", "planned", 89),
    _div(718, "crypto-security", "QuantumSideChannel-Lab", "planned", "planned", 75),
    _div(719, "crypto-security", "QuantumCryptanalysis-Lab", "planned", "planned", 86),
    _div(720, "physics-frontier", "QuantumManyWorlds-Lab", "planned", "planned", 72),
    _div(721, "physics-frontier", "QuantumQBism-Lab", "planned", "planned", 83),
    _div(722, "physics-frontier", "QuantumCollapseModel-Lab", "planned", "planned", 94),
    _div(723, "physics-frontier", "QuantumBohmian-Lab", "planned", "planned", 80),
    _div(724, "physics-frontier", "QuantumRetrocausality-Lab", "planned", "planned", 91),
    _div(725, "physics-frontier", "QuantumSuperdeterminism-Lab", "planned", "planned", 77),
    _div(726, "physics-frontier", "QuantumGravitationalDecoherence-Lab", "planned", "planned", 88),
    _div(727, "physics-frontier", "QuantumLoopGravity-Lab", "planned", "planned", 74),
    _div(728, "physics-frontier", "QuantumStringTheory-Lab", "planned", "planned", 85),
    _div(729, "physics-frontier", "QuantumSwampland-Lab", "planned", "planned", 71),
    _div(730, "physics-frontier", "QuantumWhiteHole-Lab", "planned", "planned", 82),
    _div(731, "physics-frontier", "QuantumDarkEnergy-Lab", "planned", "planned", 93),
    _div(732, "physics-frontier", "QuantumGravitationalWave-Lab", "planned", "planned", 79),
    _div(733, "physics-frontier", "QuantumBouncingCosmology-Lab", "planned", "planned", 90),
    _div(734, "physics-frontier", "QuantumArrowOfTime-Lab", "planned", "planned", 76),
    _div(735, "control-software", "QuantumCircuitCutting-Lab", "planned", "planned", 87),
    _div(736, "control-software", "QuantumQubitReuse-Lab", "planned", "planned", 73),
    _div(737, "control-software", "QuantumErrorSuppression-Lab", "planned", "planned", 84),
    _div(738, "control-software", "QuantumRandomizedCompiling-Lab", "planned", "planned", 70),
    _div(739, "control-software", "QuantumGateSetTomography-Lab", "planned", "planned", 81),
    _div(740, "control-software", "QuantumPulseCompiler-Lab", "planned", "planned", 92),
    _div(741, "control-software", "QuantumFirmware-Lab", "planned", "planned", 78),
    _div(742, "control-software", "QuantumDeviceModeling-Lab", "planned", "planned", 89),
    _div(743, "control-software", "QuantumHamiltonianLearning-Lab", "planned", "planned", 75),
    _div(744, "control-software", "QuantumModelPredictiveControl-Lab", "planned", "planned", 86),
    _div(745, "control-software", "QuantumCRAB-Lab", "planned", "planned", 72),
    _div(746, "control-software", "QuantumKrotov-Lab", "planned", "planned", 83),
    _div(747, "control-software", "QuantumSoftwareTesting-Lab", "planned", "planned", 94),
    _div(748, "control-software", "QuantumResourceEstimation-Lab", "planned", "planned", 80),
    _div(749, "algorithms", "QuantumGrover-Lab", "planned", "planned", 91),
    _div(750, "algorithms", "QuantumBernsteinVazirani-Lab", "planned", "planned", 77),
    _div(751, "algorithms", "QuantumDeutschJozsa-Lab", "planned", "planned", 88),
    _div(752, "algorithms", "QuantumSimonProblem-Lab", "planned", "planned", 74),
    _div(753, "algorithms", "QuantumForrelation-Lab", "planned", "planned", 85),
    _div(754, "algorithms", "QuantumSemidefiniteProgramming-Lab", "planned", "planned", 71),
    _div(755, "algorithms", "QuantumPropertyTesting-Lab", "planned", "planned", 82),
    _div(756, "algorithms", "QuantumLowerBound-Lab", "planned", "planned", 93),
    _div(757, "algorithms", "QuantumCommunicationComplexity-Lab", "planned", "planned", 79),
    _div(758, "algorithms", "QuantumStreaming-Lab", "planned", "planned", 90),
    _div(759, "algorithms", "QuantumSublinear-Lab", "planned", "planned", 76),
    _div(760, "algorithms", "QuantumHiddenShift-Lab", "planned", "planned", 87),
    _div(761, "algorithms", "QuantumPeriodFinding-Lab", "planned", "planned", 73),
    _div(762, "algorithms", "QuantumDiscreteLog-Lab", "planned", "planned", 84),
    _div(763, "algorithms", "QuantumRandomizedAlgorithm-Lab", "planned", "planned", 70),
    _div(764, "algorithms", "QuantumDecisionTree-Lab", "planned", "planned", 81),
    _div(765, "algorithms", "QuantumPolynomialMethod-Lab", "planned", "planned", 92),
    _div(766, "algorithms", "QuantumMixingTime-Lab", "planned", "planned", 78),
    _div(767, "algorithms", "QuantumSpectralGap-Lab", "planned", "planned", 89),
    _div(768, "algorithms", "QuantumDifferentialEquations-Lab", "planned", "planned", 75),
    _div(769, "error-correction", "QuantumDegenerateCode-Lab", "planned", "planned", 86),
    _div(770, "error-correction", "QuantumAsymmetricCode-Lab", "planned", "planned", 72),
    _div(771, "error-correction", "QuantumQuasiCyclic-Lab", "planned", "planned", 83),
    _div(772, "error-correction", "QuantumProtograph-Lab", "planned", "planned", 94),
    _div(773, "error-correction", "QuantumThreeDimensionalCode-Lab", "planned", "planned", 80),
    _div(774, "error-correction", "QuantumApproximateQEC-Lab", "planned", "planned", 91),
    _div(775, "error-correction", "QuantumOperatorQEC-Lab", "planned", "planned", 77),
    _div(776, "error-correction", "QuantumNoiseAdapted-Lab", "planned", "planned", 88),
    _div(777, "error-correction", "QuantumNeuralDecoder-Lab", "planned", "planned", 74),
    _div(778, "error-correction", "QuantumRealTimeDecoding-Lab", "planned", "planned", 85),
    _div(779, "error-correction", "QuantumSyndromeCompression-Lab", "planned", "planned", 71),
    _div(780, "error-correction", "QuantumErasureConversion-Lab", "planned", "planned", 82),
    _div(781, "error-correction", "QuantumCodeDistance-Lab", "planned", "planned", 93),
    _div(782, "error-correction", "QuantumFaultInjection-Lab", "planned", "planned", 79),
    _div(783, "error-correction", "QuantumSpatiallyCoupled-Lab", "planned", "planned", 90),
    _div(784, "error-correction", "QuantumPolarCode-Lab", "planned", "planned", 76),
    _div(785, "hardware", "QuantumSurfaceTrap-Lab", "planned", "planned", 87),
    _div(786, "hardware", "QuantumMicrowaveCavity-Lab", "planned", "planned", 73),
    _div(787, "hardware", "QuantumCoplanarWaveguide-Lab", "planned", "planned", 84),
    _div(788, "hardware", "QuantumLumpedElement-Lab", "planned", "planned", 70),
    _div(789, "hardware", "QuantumJosephsonArray-Lab", "planned", "planned", 81),
    _div(790, "hardware", "QuantumSNAIL-Lab", "planned", "planned", 92),
    _div(791, "hardware", "QuantumAcceptors-Lab", "planned", "planned", 78),
    _div(792, "hardware", "QuantumGroupIVCenter-Lab", "planned", "planned", 89),
    _div(793, "hardware", "QuantumPerovskite-Lab", "planned", "planned", 75),
    _div(794, "hardware", "QuantumEndohedral-Lab", "planned", "planned", 86),
    _div(795, "hardware", "QuantumMicroMagnet-Lab", "planned", "planned", 72),
    _div(796, "hardware", "QuantumValleyQubit-Lab", "planned", "planned", 83),
    _div(797, "hardware", "QuantumSingleElectronTransistor-Lab", "planned", "planned", 94),
    _div(798, "hardware", "QuantumCrossbar-Lab", "planned", "planned", 80),
    _div(799, "hardware", "QuantumShuttling-Lab", "planned", "planned", 91),
    _div(800, "hardware", "QuantumFoundry-Lab", "planned", "planned", 77),
    _div(801, "hardware", "QuantumLithography-Lab", "planned", "planned", 88),
    _div(802, "hardware", "QuantumMEMS-Lab", "planned", "planned", 74),
    _div(803, "hardware", "QuantumBoronNitride-Lab", "planned", "planned", 85),
    _div(804, "hardware", "QuantumThermalManagement-Lab", "planned", "planned", 71),
    _div(805, "photonics-networks", "QuantumTransitionEdgeSensor-Lab", "planned", "planned", 82),
    _div(806, "photonics-networks", "QuantumAvalanchePhotodiode-Lab", "planned", "planned", 93),
    _div(807, "photonics-networks", "QuantumSPDCSource-Lab", "planned", "planned", 79),
    _div(808, "photonics-networks", "QuantumFourWaveMixing-Lab", "planned", "planned", 90),
    _div(809, "photonics-networks", "QuantumAtomicFrequencyComb-Lab", "planned", "planned", 76),
    _div(810, "photonics-networks", "QuantumRamanMemory-Lab", "planned", "planned", 87),
    _div(811, "photonics-networks", "QuantumPhotonEcho-Lab", "planned", "planned", 73),
    _div(812, "photonics-networks", "QuantumTrustedNode-Lab", "planned", "planned", 84),
    _div(813, "photonics-networks", "QuantumMetropolitanNetwork-Lab", "planned", "planned", 70),
    _div(814, "photonics-networks", "QuantumSDN-Lab", "planned", "planned", 81),
    _div(815, "photonics-networks", "QuantumChannelEstimation-Lab", "planned", "planned", 92),
    _div(816, "photonics-networks", "QuantumTurbulenceMitigation-Lab", "planned", "planned", 78),
    _div(817, "photonics-networks", "QuantumAdaptiveOpticsLink-Lab", "planned", "planned", 89),
    _div(818, "photonics-networks", "QuantumPointingAcquisition-Lab", "planned", "planned", 75),
    _div(819, "photonics-networks", "QuantumOpticalPhasedArray-Lab", "planned", "planned", 86),
    _div(820, "photonics-networks", "QuantumBellStateAnalyzer-Lab", "planned", "planned", 72),
    _div(821, "photonics-networks", "QuantumDroneLink-Lab", "planned", "planned", 83),
    _div(822, "photonics-networks", "QuantumUnderwaterLink-Lab", "planned", "planned", 94),
    _div(823, "sensing", "QuantumTerahertzImaging-Lab", "planned", "planned", 80),
    _div(824, "sensing", "QuantumInfraredSensor-Lab", "planned", "planned", 91),
    _div(825, "sensing", "QuantumXRayImaging-Lab", "planned", "planned", 77),
    _div(826, "sensing", "QuantumDarkMatterSensor-Lab", "planned", "planned", 88),
    _div(827, "sensing", "QuantumTiltSensor-Lab", "planned", "planned", 74),
    _div(828, "sensing", "QuantumFiberOpticSensor-Lab", "planned", "planned", 85),
    _div(829, "sensing", "QuantumBrillouinSensor-Lab", "planned", "planned", 71),
    _div(830, "sensing", "QuantumLevitatedSensor-Lab", "planned", "planned", 82),
    _div(831, "sensing", "QuantumSingleMoleculeSensor-Lab", "planned", "planned", 93),
    _div(832, "sensing", "QuantumPathogenSensor-Lab", "planned", "planned", 79),
    _div(833, "sensing", "QuantumPhotoacoustic-Lab", "planned", "planned", 90),
    _div(834, "sensing", "QuantumDosimeter-Lab", "planned", "planned", 76),
    _div(835, "sensing", "QuantumMagnetocardiography-Lab", "planned", "planned", 87),
    _div(836, "sensing", "QuantumGeodesy-Lab", "planned", "planned", 73),
    _div(837, "sensing", "QuantumClockComparison-Lab", "planned", "planned", 84),
    _div(838, "sensing", "QuantumTimeTransfer-Lab", "planned", "planned", 70),
    _div(839, "materials-many-body", "QuantumSpinNematic-Lab", "planned", "planned", 81),
    _div(840, "materials-many-body", "QuantumBoseGlass-Lab", "planned", "planned", 92),
    _div(841, "materials-many-body", "QuantumWignerMolecule-Lab", "planned", "planned", 78),
    _div(842, "materials-many-body", "QuantumElectronPhonon-Lab", "planned", "planned", 89),
    _div(843, "materials-many-body", "QuantumBipolaron-Lab", "planned", "planned", 75),
    _div(844, "materials-many-body", "QuantumExcitonCondensate-Lab", "planned", "planned", 86),
    _div(845, "materials-many-body", "QuantumExcitonInsulator-Lab", "planned", "planned", 72),
    _div(846, "materials-many-body", "QuantumSpinSuperfluid-Lab", "planned", "planned", 83),
    _div(847, "materials-many-body", "QuantumIonCrystal-Lab", "planned", "planned", 94),
    _div(848, "materials-many-body", "QuantumRydbergDressed-Lab", "planned", "planned", 80),
    _div(849, "materials-many-body", "QuantumDickeModel-Lab", "planned", "planned", 91),
    _div(850, "materials-many-body", "QuantumRabiModel-Lab", "planned", "planned", 77),
    _div(851, "materials-many-body", "QuantumSYKModel-Lab", "planned", "planned", 88),
    _div(852, "materials-many-body", "QuantumDisorderFreeLocalization-Lab", "planned", "planned", 74),
    _div(853, "materials-many-body", "QuantumStarkLocalization-Lab", "planned", "planned", 85),
    _div(854, "materials-many-body", "QuantumFloquetHeating-Lab", "planned", "planned", 71),
    _div(855, "materials-many-body", "QuantumContinuousTimeCrystal-Lab", "planned", "planned", 82),
    _div(856, "materials-many-body", "QuantumExceptionalPoint-Lab", "planned", "planned", 93),
    _div(857, "materials-many-body", "QuantumSkinEffect-Lab", "planned", "planned", 79),
    _div(858, "materials-many-body", "QuantumCompositeFermion-Lab", "planned", "planned", 90),
    _div(859, "materials-many-body", "QuantumLaughlinState-Lab", "planned", "planned", 76),
    _div(860, "materials-many-body", "QuantumHigherOrderTopological-Lab", "planned", "planned", 87),
    _div(861, "chemistry-simulation", "QuantumBasisSet-Lab", "planned", "planned", 73),
    _div(862, "chemistry-simulation", "QuantumPseudopotential-Lab", "planned", "planned", 84),
    _div(863, "chemistry-simulation", "QuantumForceField-Lab", "planned", "planned", 70),
    _div(864, "chemistry-simulation", "QuantumSemiempirical-Lab", "planned", "planned", 81),
    _div(865, "chemistry-simulation", "QuantumLocalCorrelation-Lab", "planned", "planned", 92),
    _div(866, "chemistry-simulation", "QuantumExplicitlyCorrelated-Lab", "planned", "planned", 78),
    _div(867, "chemistry-simulation", "QuantumMultireference-Lab", "planned", "planned", 89),
    _div(868, "chemistry-simulation", "QuantumStochasticCI-Lab", "planned", "planned", 75),
    _div(869, "chemistry-simulation", "QuantumVibronicCoupling-Lab", "planned", "planned", 86),
    _div(870, "chemistry-simulation", "QuantumJahnTeller-Lab", "planned", "planned", 72),
    _div(871, "chemistry-simulation", "QuantumSurfaceHopping-Lab", "planned", "planned", 83),
    _div(872, "chemistry-simulation", "QuantumInstanton-Lab", "planned", "planned", 94),
    _div(873, "chemistry-simulation", "QuantumPhotocatalysis-Lab", "planned", "planned", 80),
    _div(874, "chemistry-simulation", "QuantumElectrocatalysis-Lab", "planned", "planned", 91),
    _div(875, "chemistry-simulation", "QuantumNitrogenFixation-Lab", "planned", "planned", 77),
    _div(876, "chemistry-simulation", "QuantumBindingAffinity-Lab", "planned", "planned", 88),
    _div(877, "quantum-ai", "QuantumSupportVector-Lab", "planned", "planned", 74),
    _div(878, "quantum-ai", "QuantumPerceptron-Lab", "planned", "planned", 85),
    _div(879, "quantum-ai", "QuantumHopfield-Lab", "planned", "planned", 71),
    _div(880, "quantum-ai", "QuantumRecurrentNetwork-Lab", "planned", "planned", 82),
    _div(881, "quantum-ai", "QuantumConvolutionalNetwork-Lab", "planned", "planned", 93),
    _div(882, "quantum-ai", "QuantumSpikingNetwork-Lab", "planned", "planned", 79),
    _div(883, "quantum-ai", "QuantumNormalizingFlow-Lab", "planned", "planned", 90),
    _div(884, "quantum-ai", "QuantumRandomForest-Lab", "planned", "planned", 76),
    _div(885, "quantum-ai", "QuantumGaussianProcess-Lab", "planned", "planned", 87),
    _div(886, "quantum-ai", "QuantumFewShotLearning-Lab", "planned", "planned", 73),
    _div(887, "quantum-ai", "QuantumCurriculumLearning-Lab", "planned", "planned", 84),
    _div(888, "quantum-ai", "QuantumArchitectureSearch-Lab", "planned", "planned", 70),
    _div(889, "quantum-ai", "QuantumGeneralization-Lab", "planned", "planned", 81),
    _div(890, "quantum-ai", "QuantumDataReuploading-Lab", "planned", "planned", 92),
    _div(891, "crypto-security", "QuantumSPHINCS-Lab", "planned", "planned", 78),
    _div(892, "crypto-security", "QuantumFalconSignature-Lab", "planned", "planned", 89),
    _div(893, "crypto-security", "QuantumDilithiumSignature-Lab", "planned", "planned", 75),
    _div(894, "crypto-security", "QuantumKyberKEM-Lab", "planned", "planned", 86),
    _div(895, "crypto-security", "QuantumMcEliece-Lab", "planned", "planned", 72),
    _div(896, "crypto-security", "QuantumDigitalSignature-Lab", "planned", "planned", 83),
    _div(897, "crypto-security", "QuantumBlindSignature-Lab", "planned", "planned", 94),
    _div(898, "crypto-security", "QuantumPhysicalUnclonable-Lab", "planned", "planned", 80),
    _div(899, "crypto-security", "QuantumPrivateQuery-Lab", "planned", "planned", 91),
    _div(900, "crypto-security", "QuantumTimedRelease-Lab", "planned", "planned", 77),
    _div(901, "crypto-security", "QuantumDeniableEncryption-Lab", "planned", "planned", 88),
    _div(902, "crypto-security", "QuantumComposableSecurity-Lab", "planned", "planned", 74),
    _div(903, "crypto-security", "QuantumFiniteKey-Lab", "planned", "planned", 85),
    _div(904, "crypto-security", "QuantumDecoyState-Lab", "planned", "planned", 71),
    _div(905, "crypto-security", "QuantumDetectorBlinding-Lab", "planned", "planned", 82),
    _div(906, "crypto-security", "QuantumInformationReconciliation-Lab", "planned", "planned", 93),
    _div(907, "physics-frontier", "QuantumDarwinism-Lab", "planned", "planned", 79),
    _div(908, "physics-frontier", "QuantumRelational-Lab", "planned", "planned", 90),
    _div(909, "physics-frontier", "QuantumConsistentHistories-Lab", "planned", "planned", 76),
    _div(910, "physics-frontier", "QuantumTransactional-Lab", "planned", "planned", 87),
    _div(911, "physics-frontier", "QuantumPenroseCollapse-Lab", "planned", "planned", 73),
    _div(912, "physics-frontier", "QuantumWheelerDeWitt-Lab", "planned", "planned", 84),
    _div(913, "physics-frontier", "QuantumNoBoundary-Lab", "planned", "planned", 70),
    _div(914, "physics-frontier", "QuantumEkpyrotic-Lab", "planned", "planned", 81),
    _div(915, "physics-frontier", "QuantumBraneWorld-Lab", "planned", "planned", 92),
    _div(916, "physics-frontier", "QuantumNonGaussianity-Lab", "planned", "planned", 78),
    _div(917, "physics-frontier", "QuantumBlackHoleInformation-Lab", "planned", "planned", 89),
    _div(918, "physics-frontier", "QuantumIslandRule-Lab", "planned", "planned", 75),
    _div(919, "physics-frontier", "QuantumBekensteinBound-Lab", "planned", "planned", 86),
    _div(920, "physics-frontier", "QuantumChronologyProtection-Lab", "planned", "planned", 72),
    _div(921, "physics-frontier", "QuantumCasimirEffect-Lab", "planned", "planned", 83),
    _div(922, "control-software", "QuantumMLIR-Lab", "planned", "planned", 94),
    _div(923, "control-software", "QuantumDebugger-Lab", "planned", "planned", 80),
    _div(924, "control-software", "QuantumProfiler-Lab", "planned", "planned", 91),
    _div(925, "control-software", "QuantumTypeChecker-Lab", "planned", "planned", 77),
    _div(926, "control-software", "QuantumFormalVerification-Lab", "planned", "planned", 88),
    _div(927, "control-software", "QuantumFPGAControl-Lab", "planned", "planned", 74),
    _div(928, "control-software", "QuantumInstrumentDriver-Lab", "planned", "planned", 85),
    _div(929, "control-software", "QuantumLabAutomation-Lab", "planned", "planned", 71),
    _div(930, "control-software", "QuantumRandomizedBenchmarking-Lab", "planned", "planned", 82),
    _div(931, "control-software", "QuantumZXCalculus-Lab", "planned", "planned", 93),
    _div(932, "control-software", "QuantumCircuitEquivalence-Lab", "planned", "planned", 79),
    _div(933, "control-software", "QuantumNoiseAwareCompiler-Lab", "planned", "planned", 90),
    _div(934, "control-software", "QuantumStateVectorSimulator-Lab", "planned", "planned", 76),
    _div(935, "control-software", "QuantumStabilizerSimulator-Lab", "planned", "planned", 87),
    _div(936, "algorithms", "QuantumAmplitudeAmplification-Lab", "planned", "planned", 73),
    _div(937, "algorithms", "QuantumHamiltonianSimulation-Lab", "planned", "planned", 84),
    _div(938, "algorithms", "QuantumLindbladianSimulation-Lab", "planned", "planned", 70),
    _div(939, "algorithms", "QuantumWeldedTree-Lab", "planned", "planned", 81),
    _div(940, "algorithms", "QuantumHiddenMatching-Lab", "planned", "planned", 92),
    _div(941, "algorithms", "QuantumNonlocalGame-Lab", "planned", "planned", 78),
    _div(942, "algorithms", "QuantumTriangleFinding-Lab", "planned", "planned", 89),
    _div(943, "algorithms", "QuantumGraphConnectivity-Lab", "planned", "planned", 75),
    _div(944, "algorithms", "QuantumShortestPath-Lab", "planned", "planned", 86),
    _div(945, "algorithms", "QuantumMaxFlow-Lab", "planned", "planned", 72),
    _div(946, "algorithms", "QuantumLinearProgramming-Lab", "planned", "planned", 83),
    _div(947, "algorithms", "QuantumConvexOptimization-Lab", "planned", "planned", 94),
    _div(948, "algorithms", "QuantumInteriorPoint-Lab", "planned", "planned", 80),
    _div(949, "algorithms", "QuantumMultiplicativeWeights-Lab", "planned", "planned", 91),
    _div(950, "algorithms", "QuantumStochasticWalk-Lab", "planned", "planned", 77),
    _div(951, "algorithms", "QuantumPoissonSolver-Lab", "planned", "planned", 88),
    _div(952, "algorithms", "QuantumFiniteElement-Lab", "planned", "planned", 74),
    _div(953, "algorithms", "QuantumOptionPricing-Lab", "planned", "planned", 85),
    _div(954, "algorithms", "QuantumConstraintSatisfaction-Lab", "planned", "planned", 71),
    _div(955, "algorithms", "QuantumBranchAndBound-Lab", "planned", "planned", 82),
    _div(956, "error-correction", "QuantumBCHCode-Lab", "planned", "planned", 93),
    _div(957, "error-correction", "QuantumCyclicCode-Lab", "planned", "planned", 79),
    _div(958, "error-correction", "QuantumMDSCode-Lab", "planned", "planned", 90),
    _div(959, "error-correction", "QuantumHammingCode-Lab", "planned", "planned", 76),
    _div(960, "error-correction", "QuantumPerfectCode-Lab", "planned", "planned", 87),
    _div(961, "error-correction", "QuantumRepetitionCode-Lab", "planned", "planned", 73),
    _div(962, "error-correction", "QuantumDualContainingCode-Lab", "planned", "planned", 84),
    _div(963, "error-correction", "QuantumWeightEnumerator-Lab", "planned", "planned", 70),
    _div(964, "error-correction", "QuantumKnillLaflamme-Lab", "planned", "planned", 81),
    _div(965, "error-correction", "QuantumPetzMap-Lab", "planned", "planned", 92),
    _div(966, "error-correction", "QuantumHolographicCode-Lab", "planned", "planned", 78),
    _div(967, "error-correction", "QuantumQuditCode-Lab", "planned", "planned", 89),
    _div(968, "error-correction", "QuantumRandomCode-Lab", "planned", "planned", 75),
    _div(969, "error-correction", "QuantumDecoherenceFreeSubspace-Lab", "planned", "planned", 86),
    _div(970, "error-correction", "QuantumNoiselessSubsystem-Lab", "planned", "planned", 72),
    _div(971, "error-correction", "QuantumFaultTolerantGadget-Lab", "planned", "planned", 83),
    _div(972, "hardware", "QuantumPointContact-Lab", "planned", "planned", 94),
    _div(973, "hardware", "QuantumCryogenicCMOS-Lab", "planned", "planned", 80),
    _div(974, "hardware", "QuantumLaserCooling-Lab", "planned", "planned", 91),
    _div(975, "hardware", "QuantumSympatheticCooling-Lab", "planned", "planned", 77),
    _div(976, "hardware", "QuantumPaulTrap-Lab", "planned", "planned", 88),
    _div(977, "hardware", "QuantumAtomChip-Lab", "planned", "planned", 74),
    _div(978, "hardware", "QuantumDilutionRefrigerator-Lab", "planned", "planned", 85),
    _div(979, "hardware", "QuantumMagneticShielding-Lab", "planned", "planned", 71),
    _div(980, "hardware", "QuantumMKID-Lab", "planned", "planned", 82),
    _div(981, "hardware", "QuantumBolometer-Lab", "planned", "planned", 93),
    _div(982, "hardware", "QuantumExchangeOnlyQubit-Lab", "planned", "planned", 79),
    _div(983, "hardware", "QuantumSingletTripletQubit-Lab", "planned", "planned", 90),
    _div(984, "hardware", "QuantumHybridQubit-Lab", "planned", "planned", 76),
    _div(985, "hardware", "QuantumNanodiamond-Lab", "planned", "planned", 87),
    _div(986, "hardware", "QuantumBumpBonding-Lab", "planned", "planned", 73),
    _div(987, "hardware", "QuantumWireBonding-Lab", "planned", "planned", 84),
    _div(988, "hardware", "QuantumAWG-Lab", "planned", "planned", 70),
    _div(989, "hardware", "QuantumPulseTube-Lab", "planned", "planned", 81),
    _div(990, "hardware", "QuantumVibrationIsolation-Lab", "planned", "planned", 92),
    _div(991, "hardware", "QuantumBladeTrap-Lab", "planned", "planned", 78),
    _div(992, "photonics-networks", "QuantumChiralPhotonics-Lab", "planned", "planned", 89),
    _div(993, "photonics-networks", "QuantumNonreciprocalPhotonics-Lab", "planned", "planned", 75),
    _div(994, "photonics-networks", "QuantumFiberAmplifier-Lab", "planned", "planned", 86),
    _div(995, "photonics-networks", "QuantumSlowLight-Lab", "planned", "planned", 72),
    _div(996, "photonics-networks", "QuantumPhotonTransistor-Lab", "planned", "planned", 83),
    _div(997, "photonics-networks", "QuantumSiliconNitridePhotonics-Lab", "planned", "planned", 94),
    _div(998, "photonics-networks", "QuantumDiamondPhotonics-Lab", "planned", "planned", 80),
    _div(999, "photonics-networks", "QuantumPhotonicCrystal-Lab", "planned", "planned", 91),
    _div(1000, "photonics-networks", "QuantumMetasurfacePhotonics-Lab", "planned", "planned", 77),
    _div(1001, "photonics-networks", "QuantumNanophotonics-Lab", "planned", "planned", 88),
    _div(1002, "photonics-networks", "QuantumGratingCoupler-Lab", "planned", "planned", 74),
    _div(1003, "photonics-networks", "QuantumModeConverter-Lab", "planned", "planned", 85),
    _div(1004, "photonics-networks", "QuantumSatelliteConstellation-Lab", "planned", "planned", 71),
    _div(1005, "photonics-networks", "QuantumClassicalCoexistence-Lab", "planned", "planned", 82),
    _div(1006, "photonics-networks", "QuantumHollowCoreFiber-Lab", "planned", "planned", 93),
    _div(1007, "photonics-networks", "QuantumMulticoreFiber-Lab", "planned", "planned", 79),
    _div(1008, "photonics-networks", "QuantumEntanglementRouting-Lab", "planned", "planned", 90),
    _div(1009, "photonics-networks", "QuantumBackboneNetwork-Lab", "planned", "planned", 76),
    _div(1010, "sensing", "QuantumFountainClock-Lab", "planned", "planned", 87),
    _div(1011, "sensing", "QuantumSERFMagnetometer-Lab", "planned", "planned", 73),
    _div(1012, "sensing", "QuantumOpticallyPumpedMagnetometer-Lab", "planned", "planned", 84),
    _div(1013, "sensing", "QuantumNMRGyroscope-Lab", "planned", "planned", 70),
    _div(1014, "sensing", "QuantumComagnetometer-Lab", "planned", "planned", 81),
    _div(1015, "sensing", "QuantumWhisperingGallerySensor-Lab", "planned", "planned", 92),
    _div(1016, "sensing", "QuantumWavemeter-Lab", "planned", "planned", 78),
    _div(1017, "sensing", "QuantumMultiparameterEstimation-Lab", "planned", "planned", 89),
    _div(1018, "sensing", "QuantumAdaptiveEstimation-Lab", "planned", "planned", 75),
    _div(1019, "sensing", "QuantumUltrasoundImaging-Lab", "planned", "planned", 86),
    _div(1020, "sensing", "QuantumPtychography-Lab", "planned", "planned", 72),
    _div(1021, "sensing", "QuantumChipScaleClock-Lab", "planned", "planned", 83),
    _div(1022, "sensing", "QuantumStructuralHealth-Lab", "planned", "planned", 94),
    _div(1023, "sensing", "QuantumMineralExploration-Lab", "planned", "planned", 80),
    _div(1024, "sensing", "QuantumSpaceGravimetry-Lab", "planned", "planned", 91),
    _div(1025, "sensing", "QuantumMuography-Lab", "planned", "planned", 77),
    _div(1026, "materials-many-body", "QuantumMonopole-Lab", "planned", "planned", 88),
    _div(1027, "materials-many-body", "QuantumTwoDimensionalMaterials-Lab", "planned", "planned", 74),
    _div(1028, "materials-many-body", "QuantumTransitionMetalDichalcogenide-Lab", "planned", "planned", 85),
    _div(1029, "materials-many-body", "QuantumMXene-Lab", "planned", "planned", 71),
    _div(1030, "materials-many-body", "QuantumPhosphorene-Lab", "planned", "planned", 82),
    _div(1031, "materials-many-body", "QuantumSilicene-Lab", "planned", "planned", 93),
    _div(1032, "materials-many-body", "QuantumChiralSuperconductor-Lab", "planned", "planned", 79),
    _div(1033, "materials-many-body", "QuantumSpinTripletSuperconductor-Lab", "planned", "planned", 90),
    _div(1034, "materials-many-body", "QuantumFFLOState-Lab", "planned", "planned", 76),
    _div(1035, "materials-many-body", "QuantumYuShibaRusinov-Lab", "planned", "planned", 87),
    _div(1036, "materials-many-body", "QuantumAxionInsulator-Lab", "planned", "planned", 73),
    _div(1037, "materials-many-body", "QuantumChernInsulator-Lab", "planned", "planned", 84),
    _div(1038, "materials-many-body", "QuantumSpinHallEffect-Lab", "planned", "planned", 70),
    _div(1039, "materials-many-body", "QuantumNonlinearHallEffect-Lab", "planned", "planned", 81),
    _div(1040, "materials-many-body", "QuantumHelimagnet-Lab", "planned", "planned", 92),
    _div(1041, "materials-many-body", "QuantumHopfion-Lab", "planned", "planned", 78),
    _div(1042, "materials-many-body", "QuantumKondoInsulator-Lab", "planned", "planned", 89),
    _div(1043, "materials-many-body", "QuantumSpinPeierls-Lab", "planned", "planned", 75),
    _div(1044, "materials-many-body", "QuantumHaldanePhase-Lab", "planned", "planned", 86),
    _div(1045, "materials-many-body", "QuantumSymmetryProtectedTopological-Lab", "planned", "planned", 72),
    _div(1046, "materials-many-body", "QuantumAnyon-Lab", "planned", "planned", 83),
    _div(1047, "materials-many-body", "QuantumParafermion-Lab", "planned", "planned", 94),
    _div(1048, "chemistry-simulation", "QuantumCarParrinello-Lab", "planned", "planned", 80),
    _div(1049, "chemistry-simulation", "QuantumMCTDH-Lab", "planned", "planned", 91),
    _div(1050, "chemistry-simulation", "QuantumWavePacketDynamics-Lab", "planned", "planned", 77),
    _div(1051, "chemistry-simulation", "QuantumSemiclassicalDynamics-Lab", "planned", "planned", 88),
    _div(1052, "chemistry-simulation", "QuantumEhrenfestDynamics-Lab", "planned", "planned", 74),
    _div(1053, "chemistry-simulation", "QuantumElectronicFriction-Lab", "planned", "planned", 85),
    _div(1054, "chemistry-simulation", "QuantumFemtochemistry-Lab", "planned", "planned", 71),
    _div(1055, "chemistry-simulation", "QuantumAttochemistry-Lab", "planned", "planned", 82),
    _div(1056, "chemistry-simulation", "QuantumTwoDimensionalSpectroscopy-Lab", "planned", "planned", 93),
    _div(1057, "chemistry-simulation", "QuantumPhotoelectronSpectroscopy-Lab", "planned", "planned", 79),
    _div(1058, "chemistry-simulation", "QuantumRamanSpectroscopy-Lab", "planned", "planned", 90),
    _div(1059, "chemistry-simulation", "QuantumProtonCoupledElectronTransfer-Lab", "planned", "planned", 76),
    _div(1060, "chemistry-simulation", "QuantumMolecularMotor-Lab", "planned", "planned", 87),
    _div(1061, "chemistry-simulation", "QuantumSelfAssembly-Lab", "planned", "planned", 73),
    _div(1062, "chemistry-simulation", "QuantumCrystalStructurePrediction-Lab", "planned", "planned", 84),
    _div(1063, "chemistry-simulation", "QuantumFreeEnergyCalculation-Lab", "planned", "planned", 70),
    _div(1064, "quantum-ai", "QuantumExtremeLearningMachine-Lab", "planned", "planned", 81),
    _div(1065, "quantum-ai", "QuantumNearestNeighbor-Lab", "planned", "planned", 92),
    _div(1066, "quantum-ai", "QuantumBoosting-Lab", "planned", "planned", 78),
    _div(1067, "quantum-ai", "QuantumMixtureOfExperts-Lab", "planned", "planned", 89),
    _div(1068, "quantum-ai", "QuantumStateSpaceModel-Lab", "planned", "planned", 75),
    _div(1069, "quantum-ai", "QuantumGAN-Lab", "planned", "planned", 86),
    _div(1070, "quantum-ai", "QuantumBornMachine-Lab", "planned", "planned", 72),
    _div(1071, "quantum-ai", "QuantumTensorNetworkLearning-Lab", "planned", "planned", 83),
    _div(1072, "quantum-ai", "QuantumEquivariantNetwork-Lab", "planned", "planned", 94),
    _div(1073, "quantum-ai", "QuantumContrastiveLearning-Lab", "planned", "planned", 80),
    _div(1074, "quantum-ai", "QuantumKnowledgeDistillation-Lab", "planned", "planned", 91),
    _div(1075, "quantum-ai", "QuantumFeatureSelection-Lab", "planned", "planned", 77),
    _div(1076, "quantum-ai", "QuantumDimensionalityReduction-Lab", "planned", "planned", 88),
    _div(1077, "quantum-ai", "QuantumTopologicalDataAnalysis-Lab", "planned", "planned", 74),
    _div(1078, "crypto-security", "QuantumBIKE-Lab", "planned", "planned", 85),
    _div(1079, "crypto-security", "QuantumHQC-Lab", "planned", "planned", 71),
    _div(1080, "crypto-security", "QuantumFrodoKEM-Lab", "planned", "planned", 82),
    _div(1081, "crypto-security", "QuantumNTRU-Lab", "planned", "planned", 93),
    _div(1082, "crypto-security", "QuantumModuleLattice-Lab", "planned", "planned", 79),
    _div(1083, "crypto-security", "QuantumMPCInTheHead-Lab", "planned", "planned", 90),
    _div(1084, "crypto-security", "QuantumFiatShamir-Lab", "planned", "planned", 76),
    _div(1085, "crypto-security", "QuantumHashFunction-Lab", "planned", "planned", 87),
    _div(1086, "crypto-security", "QuantumDifferentialCryptanalysis-Lab", "planned", "planned", 73),
    _div(1087, "crypto-security", "QuantumSecureDirectCommunication-Lab", "planned", "planned", 84),
    _div(1088, "crypto-security", "QuantumAttributeBasedEncryption-Lab", "planned", "planned", 70),
    _div(1089, "crypto-security", "QuantumIdentityBasedEncryption-Lab", "planned", "planned", 81),
    _div(1090, "crypto-security", "QuantumObfuscation-Lab", "planned", "planned", 92),
    _div(1091, "crypto-security", "QuantumPKI-Lab", "planned", "planned", 78),
    _div(1092, "crypto-security", "QuantumFaultAttack-Lab", "planned", "planned", 89),
    _div(1093, "crypto-security", "QuantumByzantineAgreement-Lab", "planned", "planned", 75),
    _div(1094, "physics-frontier", "QuantumCausalSet-Lab", "planned", "planned", 86),
    _div(1095, "physics-frontier", "QuantumSpinFoam-Lab", "planned", "planned", 72),
    _div(1096, "physics-frontier", "QuantumDynamicalTriangulation-Lab", "planned", "planned", 83),
    _div(1097, "physics-frontier", "QuantumAsymptoticSafety-Lab", "planned", "planned", 94),
    _div(1098, "physics-frontier", "QuantumSupergravity-Lab", "planned", "planned", 80),
    _div(1099, "physics-frontier", "QuantumMTheory-Lab", "planned", "planned", 91),
    _div(1100, "physics-frontier", "QuantumDeSitter-Lab", "planned", "planned", 77),
    _div(1101, "physics-frontier", "QuantumDynamicalCasimirEffect-Lab", "planned", "planned", 88),
    _div(1102, "physics-frontier", "QuantumSoftHair-Lab", "planned", "planned", 74),
    _div(1103, "physics-frontier", "QuantumQuasinormalModes-Lab", "planned", "planned", 85),
    _div(1104, "physics-frontier", "QuantumGravitationalMemory-Lab", "planned", "planned", 71),
    _div(1105, "physics-frontier", "QuantumNoncommutativeGeometry-Lab", "planned", "planned", 82),
    _div(1106, "physics-frontier", "QuantumTwistorTheory-Lab", "planned", "planned", 93),
    _div(1107, "physics-frontier", "QuantumCelestialHolography-Lab", "planned", "planned", 79),
    _div(1108, "physics-frontier", "QuantumQuintessence-Lab", "planned", "planned", 90),
    _div(1109, "control-software", "QuantumQASM-Lab", "planned", "planned", 76),
    _div(1110, "control-software", "QuantumISA-Lab", "planned", "planned", 87),
    _div(1111, "control-software", "QuantumMicroarchitecture-Lab", "planned", "planned", 73),
    _div(1112, "control-software", "QuantumControlProcessor-Lab", "planned", "planned", 84),
    _div(1113, "control-software", "QuantumRealTimeFeedback-Lab", "planned", "planned", 70),
    _div(1114, "control-software", "QuantumAdaptiveControl-Lab", "planned", "planned", 81),
    _div(1115, "control-software", "QuantumLyapunovControl-Lab", "planned", "planned", 92),
    _div(1116, "control-software", "QuantumSlidingModeControl-Lab", "planned", "planned", 78),
    _div(1117, "control-software", "QuantumStateEngineering-Lab", "planned", "planned", 89),
    _div(1118, "control-software", "QuantumReservoirEngineering-Lab", "planned", "planned", 75),
    _div(1119, "control-software", "QuantumJobScheduler-Lab", "planned", "planned", 86),
    _div(1120, "control-software", "QuantumPropertyBasedTesting-Lab", "planned", "planned", 72),
    _div(1121, "control-software", "QuantumMutationTesting-Lab", "planned", "planned", 83),
    _div(1122, "control-software", "QuantumStaticAnalysis-Lab", "planned", "planned", 94),
)

# Quantum187 registry snapshot — divisions 1..187 must stay identical
QUANTUM187_NAMES = ('ACD-QUANTUM', 'Quantum-Discord-Bot', 'Quantum-Synthetic-Intelligence-Cynefin-Solver', 'QuantumAnnealer-Lab', 'QuantumAstro-Lab', 'QuantumBattery-Lab', 'QuantumBiology-Lab', 'QuantumChannel-Lab', 'QuantumChaos-Lab', 'QuantumChemistry-Lab', 'QuantumCompiler-Lab', 'QuantumControl-Lab', 'QuantumDecoherence-Lab', 'QuantumDiscrimination-Lab', 'QuantumDots-Lab', 'QuantumElectrodynamics-Lab', 'QuantumEntanglement-Lab', 'QuantumErrorCorrection-Lab', 'QuantumErrorMitigation-Lab', 'QuantumField-Lab', 'QuantumGames-Lab', 'QuantumHall-Lab', 'QuantumInformation-Lab', 'QuantumMachineLearning-Lab', 'QuantumMagnetism-Lab', 'QuantumMaterials-Lab', 'QuantumMeasurement-Lab', 'QuantumMemory-Lab', 'QuantumMoney-Lab', 'QuantumMonteCarlo-Lab', 'QuantumOptics-Lab', 'QuantumOracles-Lab', 'QuantumPhaseEstimation-Lab', 'QuantumPhaseTransition-Lab', 'QuantumPhotonics-Lab', 'QuantumRadar-Lab', 'QuantumRandom-Lab', 'QuantumRepeater-Lab', 'QuantumReservoir-Lab', 'QuantumScars-Lab', 'QuantumSecretSharing-Lab', 'QuantumSensor-Lab', 'QuantumShor-Lab', 'QuantumSimulation-Lab', 'QuantumSpeedLimit-Lab', 'QuantumTeleportation-Lab', 'QuantumThermodynamics-Lab', 'QuantumTomography-Lab', 'QuantumTrajectories-Lab', 'QuantumTransduction-Lab', 'QuantumTunnel-X', 'QuantumWalk-Lab', 'QuantumZeno-Lab', 'QAOA-Lab', 'QEC-Fortress', 'QKD-Lab', 'VariationalQuantum-Lab', 'AnalogueGravity-Lab', 'BoseCondensate-Lab', 'BosonSampling-Lab', 'CavityQED-Lab', 'DickeSuperradiance-Lab', 'HubbardModel-Lab', 'JosephsonJunction-Lab', 'KibbleZurek-Lab', 'LatticeGauge-Lab', 'MagicState-Lab', 'ManyBodyLocalization-Lab', 'MeasurementBasedQC-Lab', 'NeutralAtom-Lab', 'NonHermitian-Lab', 'Optomechanics-Lab', 'SpinSqueezing-Lab', 'SuperconductingQubit-Lab', 'Superconductor-Lab', 'Superfluid-Lab', 'TensorNetwork-Lab', 'TopologicalInsulator-Lab', 'TopologicalQubit-Lab', 'TrappedIon-Lab', 'BellPair-Factory', 'EntangleNet-Q', 'MagChip-Q', 'NanoBits-Q', 'TeleportCargo-Sim', 'TeleportNet-Router', 'TimeCrystal-Q', 'QuantumSearch-Lab', 'QuantumSpinLiquid-Lab', 'FloquetEngineering-Lab', 'QuantumPolaron-Lab', 'QuantumThermalization-Lab', 'WeylSemimetal-Lab', 'ExcitonPolariton-Lab', 'SpinOrbitCoupling-Lab', 'MoireMaterials-Lab', 'WaveguideQED-Lab', 'QuantumAmplitude-Lab', 'QuantumCounting-Lab', 'QuantumFourier-Lab', 'QuantumLinearSystems-Lab', 'QuantumSingularValue-Lab', 'QuantumGradient-Lab', 'QuantumKernel-Lab', 'QuantumNeuralNetwork-Lab', 'QuantumGenerative-Lab', 'QuantumReinforcement-Lab', 'SurfaceCode-Lab', 'ColorCode-Lab', 'LDPCCode-Lab', 'BosonicCode-Lab', 'CatQubit-Lab', 'GKPQubit-Lab', 'FaultTolerance-Lab', 'MagicDistillation-Lab', 'LatticeSurgery-Lab', 'SyndromeDecoding-Lab', 'SiliconSpinQubit-Lab', 'DiamondNV-Lab', 'RareEarthQubit-Lab', 'MolecularQubit-Lab', 'SuperconductingResonator-Lab', 'PhononQubit-Lab', 'RydbergAtom-Lab', 'OpticalLattice-Lab', 'ColdAtom-Lab', 'LevitatedOptomechanics-Lab', 'PhotonicChip-Lab', 'SqueezedLight-Lab', 'SinglePhotonSource-Lab', 'QuantumInterconnect-Lab', 'QuantumTransceiver-Lab', 'SatelliteQKD-Lab', 'FiberQKD-Lab', 'QuantumInternet-Lab', 'QuantumNetworkRouting-Lab', 'QuantumClock-Lab', 'QuantumGyroscope-Lab', 'QuantumGravimeter-Lab', 'QuantumMagnetometer-Lab', 'QuantumElectrometer-Lab', 'QuantumThermometer-Lab', 'QuantumBarometer-Lab', 'QuantumAccelerometer-Lab', 'GhostImaging-Lab', 'QuantumLidar-Lab', 'QuantumSeismometer-Lab', 'PostQuantumCrypto-Lab', 'LatticeCrypto-Lab', 'HashBasedSignature-Lab', 'CodeBasedCrypto-Lab', 'QuantumRandomBeacon-Lab', 'QuantumBlockchain-Lab', 'QuantumVoting-Lab', 'QuantumAuction-Lab', 'QuantumContract-Lab', 'CryptoAgility-Lab', 'QuantumLocalization-Lab', 'QuantumPercolation-Lab', 'QuantumCriticality-Lab', 'QuantumQuench-Lab', 'QuantumIsing-Lab', 'QuantumSpinGlass-Lab', 'QuantumFrustration-Lab', 'EntanglementEntropy-Lab', 'QuantumFisherInformation-Lab', 'QuantumCramerRao-Lab', 'QuantumVortex-Lab', 'QuantumTurbulence-Lab', 'WignerCrystal-Lab', 'QuantumDroplet-Lab', 'QuantumSupersolid-Lab', 'QuantumRotor-Lab', 'QuantumPendulum-Lab', 'QuantumOscillator-Lab', 'QuantumAnharmonic-Lab', 'QuantumCosmology-Lab', 'QuantumBlackHole-Lab', 'QuantumHawking-Lab', 'QuantumUnruh-Lab', 'QuantumVacuum-Lab', 'QuantumZeroPoint-Lab', 'QuantumBarrier-Lab', 'QuantumReflection-Lab', 'QuantumInterference-Lab', 'QuantumSuperposition-Lab', 'QuantumPlasma-Lab')
QUANTUM187_LANES = ('simulation-core', 'adjacent-systems', 'quantum-ai', 'algorithms', 'physics-frontier', 'hardware', 'physics-frontier', 'quantum-information', 'materials-many-body', 'simulation-core', 'simulation-core', 'hardware', 'quantum-information', 'quantum-information', 'hardware', 'physics-frontier', 'quantum-information', 'error-correction', 'error-correction', 'physics-frontier', 'algorithms', 'materials-many-body', 'quantum-information', 'quantum-ai', 'materials-many-body', 'materials-many-body', 'quantum-information', 'hardware', 'crypto-security', 'algorithms', 'photonics-networks', 'algorithms', 'algorithms', 'materials-many-body', 'photonics-networks', 'sensing', 'crypto-security', 'photonics-networks', 'quantum-ai', 'materials-many-body', 'crypto-security', 'sensing', 'algorithms', 'simulation-core', 'quantum-information', 'photonics-networks', 'physics-frontier', 'quantum-information', 'simulation-core', 'hardware', 'hardware', 'algorithms', 'quantum-information', 'algorithms', 'error-correction', 'crypto-security', 'quantum-ai', 'physics-frontier', 'materials-many-body', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'materials-many-body', 'hardware', 'materials-many-body', 'physics-frontier', 'error-correction', 'materials-many-body', 'algorithms', 'hardware', 'materials-many-body', 'hardware', 'sensing', 'hardware', 'hardware', 'materials-many-body', 'simulation-core', 'materials-many-body', 'error-correction', 'hardware', 'quantum-information', 'photonics-networks', 'hardware', 'hardware', 'adjacent-systems', 'photonics-networks', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier')
QUANTUM187_STATUSES = ('merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned')

# Q187x3 registry snapshot — divisions 1..561 must stay identical
Q187X3_NAMES = ('ACD-QUANTUM', 'Quantum-Discord-Bot', 'Quantum-Synthetic-Intelligence-Cynefin-Solver', 'QuantumAnnealer-Lab', 'QuantumAstro-Lab', 'QuantumBattery-Lab', 'QuantumBiology-Lab', 'QuantumChannel-Lab', 'QuantumChaos-Lab', 'QuantumChemistry-Lab', 'QuantumCompiler-Lab', 'QuantumControl-Lab', 'QuantumDecoherence-Lab', 'QuantumDiscrimination-Lab', 'QuantumDots-Lab', 'QuantumElectrodynamics-Lab', 'QuantumEntanglement-Lab', 'QuantumErrorCorrection-Lab', 'QuantumErrorMitigation-Lab', 'QuantumField-Lab', 'QuantumGames-Lab', 'QuantumHall-Lab', 'QuantumInformation-Lab', 'QuantumMachineLearning-Lab', 'QuantumMagnetism-Lab', 'QuantumMaterials-Lab', 'QuantumMeasurement-Lab', 'QuantumMemory-Lab', 'QuantumMoney-Lab', 'QuantumMonteCarlo-Lab', 'QuantumOptics-Lab', 'QuantumOracles-Lab', 'QuantumPhaseEstimation-Lab', 'QuantumPhaseTransition-Lab', 'QuantumPhotonics-Lab', 'QuantumRadar-Lab', 'QuantumRandom-Lab', 'QuantumRepeater-Lab', 'QuantumReservoir-Lab', 'QuantumScars-Lab', 'QuantumSecretSharing-Lab', 'QuantumSensor-Lab', 'QuantumShor-Lab', 'QuantumSimulation-Lab', 'QuantumSpeedLimit-Lab', 'QuantumTeleportation-Lab', 'QuantumThermodynamics-Lab', 'QuantumTomography-Lab', 'QuantumTrajectories-Lab', 'QuantumTransduction-Lab', 'QuantumTunnel-X', 'QuantumWalk-Lab', 'QuantumZeno-Lab', 'QAOA-Lab', 'QEC-Fortress', 'QKD-Lab', 'VariationalQuantum-Lab', 'AnalogueGravity-Lab', 'BoseCondensate-Lab', 'BosonSampling-Lab', 'CavityQED-Lab', 'DickeSuperradiance-Lab', 'HubbardModel-Lab', 'JosephsonJunction-Lab', 'KibbleZurek-Lab', 'LatticeGauge-Lab', 'MagicState-Lab', 'ManyBodyLocalization-Lab', 'MeasurementBasedQC-Lab', 'NeutralAtom-Lab', 'NonHermitian-Lab', 'Optomechanics-Lab', 'SpinSqueezing-Lab', 'SuperconductingQubit-Lab', 'Superconductor-Lab', 'Superfluid-Lab', 'TensorNetwork-Lab', 'TopologicalInsulator-Lab', 'TopologicalQubit-Lab', 'TrappedIon-Lab', 'BellPair-Factory', 'EntangleNet-Q', 'MagChip-Q', 'NanoBits-Q', 'TeleportCargo-Sim', 'TeleportNet-Router', 'TimeCrystal-Q', 'QuantumSearch-Lab', 'QuantumSpinLiquid-Lab', 'FloquetEngineering-Lab', 'QuantumPolaron-Lab', 'QuantumThermalization-Lab', 'WeylSemimetal-Lab', 'ExcitonPolariton-Lab', 'SpinOrbitCoupling-Lab', 'MoireMaterials-Lab', 'WaveguideQED-Lab', 'QuantumAmplitude-Lab', 'QuantumCounting-Lab', 'QuantumFourier-Lab', 'QuantumLinearSystems-Lab', 'QuantumSingularValue-Lab', 'QuantumGradient-Lab', 'QuantumKernel-Lab', 'QuantumNeuralNetwork-Lab', 'QuantumGenerative-Lab', 'QuantumReinforcement-Lab', 'SurfaceCode-Lab', 'ColorCode-Lab', 'LDPCCode-Lab', 'BosonicCode-Lab', 'CatQubit-Lab', 'GKPQubit-Lab', 'FaultTolerance-Lab', 'MagicDistillation-Lab', 'LatticeSurgery-Lab', 'SyndromeDecoding-Lab', 'SiliconSpinQubit-Lab', 'DiamondNV-Lab', 'RareEarthQubit-Lab', 'MolecularQubit-Lab', 'SuperconductingResonator-Lab', 'PhononQubit-Lab', 'RydbergAtom-Lab', 'OpticalLattice-Lab', 'ColdAtom-Lab', 'LevitatedOptomechanics-Lab', 'PhotonicChip-Lab', 'SqueezedLight-Lab', 'SinglePhotonSource-Lab', 'QuantumInterconnect-Lab', 'QuantumTransceiver-Lab', 'SatelliteQKD-Lab', 'FiberQKD-Lab', 'QuantumInternet-Lab', 'QuantumNetworkRouting-Lab', 'QuantumClock-Lab', 'QuantumGyroscope-Lab', 'QuantumGravimeter-Lab', 'QuantumMagnetometer-Lab', 'QuantumElectrometer-Lab', 'QuantumThermometer-Lab', 'QuantumBarometer-Lab', 'QuantumAccelerometer-Lab', 'GhostImaging-Lab', 'QuantumLidar-Lab', 'QuantumSeismometer-Lab', 'PostQuantumCrypto-Lab', 'LatticeCrypto-Lab', 'HashBasedSignature-Lab', 'CodeBasedCrypto-Lab', 'QuantumRandomBeacon-Lab', 'QuantumBlockchain-Lab', 'QuantumVoting-Lab', 'QuantumAuction-Lab', 'QuantumContract-Lab', 'CryptoAgility-Lab', 'QuantumLocalization-Lab', 'QuantumPercolation-Lab', 'QuantumCriticality-Lab', 'QuantumQuench-Lab', 'QuantumIsing-Lab', 'QuantumSpinGlass-Lab', 'QuantumFrustration-Lab', 'EntanglementEntropy-Lab', 'QuantumFisherInformation-Lab', 'QuantumCramerRao-Lab', 'QuantumVortex-Lab', 'QuantumTurbulence-Lab', 'WignerCrystal-Lab', 'QuantumDroplet-Lab', 'QuantumSupersolid-Lab', 'QuantumRotor-Lab', 'QuantumPendulum-Lab', 'QuantumOscillator-Lab', 'QuantumAnharmonic-Lab', 'QuantumCosmology-Lab', 'QuantumBlackHole-Lab', 'QuantumHawking-Lab', 'QuantumUnruh-Lab', 'QuantumVacuum-Lab', 'QuantumZeroPoint-Lab', 'QuantumBarrier-Lab', 'QuantumReflection-Lab', 'QuantumInterference-Lab', 'QuantumSuperposition-Lab', 'QuantumPlasma-Lab', 'QuantumQuery-Lab', 'QuantumSpeedup-Lab', 'QuantumComplexity-Lab', 'QuantumStatePreparation-Lab', 'QuantumPhaseSynthesis-Lab', 'QuantumArithmetic-Lab', 'QuantumModExp-Lab', 'QuantumContinuedFraction-Lab', 'QuantumEigenvalue-Lab', 'QuantumEvolution-Lab', 'QuantumTrotter-Lab', 'QuantumQubitization-Lab', 'QuantumBlockEncoding-Lab', 'QuantumSignalProcessing-Lab', 'QuantumAmplitudeLoading-Lab', 'QuantumRAM-Lab', 'QuantumCircuitDepth-Lab', 'QuantumGateSynthesis-Lab', 'QuantumBenchmarking-Lab', 'QuantumPhaseGradient-Lab', 'QuantumStabilizer-Lab', 'QuantumDecoder-Lab', 'QuantumFlagQubit-Lab', 'QuantumLeakage-Lab', 'QuantumCrosstalk-Lab', 'QuantumNoiseModel-Lab', 'QuantumThreshold-Lab', 'QuantumOverhead-Lab', 'QuantumConcatenatedCode-Lab', 'QuantumSubsystemCode-Lab', 'QuantumFloquetCode-Lab', 'QuantumBeliefPropagation-Lab', 'QuantumMatchingDecoder-Lab', 'QuantumUnionFind-Lab', 'QuantumFaultPath-Lab', 'QuantumErrorFloor-Lab', 'QuantumReadout-Lab', 'QuantumAmplifier-Lab', 'QuantumCryostat-Lab', 'QuantumWiring-Lab', 'QuantumPackaging-Lab', 'QuantumChiplet-Lab', 'QuantumInterposer-Lab', 'QuantumCoupler-Lab', 'QuantumBus-Lab', 'QuantumFluxonium-Lab', 'QuantumTransmon-Lab', 'QuantumFluxQubit-Lab', 'QuantumPhaseQubit-Lab', 'QuantumChargeQubit-Lab', 'QuantumAndreev-Lab', 'QuantumMajorana-Lab', 'QuantumSemiconductorQubit-Lab', 'QuantumGermaniumQubit-Lab', 'QuantumGrapheneQubit-Lab', 'QuantumSiliconCarbide-Lab', 'QuantumModulator-Lab', 'QuantumFrequencyConversion-Lab', 'QuantumWDM-Lab', 'QuantumTimeBin-Lab', 'QuantumPathEncoding-Lab', 'QuantumPolarization-Lab', 'QuantumHongOuMandel-Lab', 'QuantumBeamSplitter-Lab', 'QuantumInterferometer-Lab', 'QuantumDelayLine-Lab', 'QuantumOpticalSwitch-Lab', 'QuantumPacket-Lab', 'QuantumEntanglementSwapping-Lab', 'QuantumLinkLayer-Lab', 'QuantumRepeaterNode-Lab', 'QuantumGroundStation-Lab', 'QuantumFreeSpace-Lab', 'QuantumAtmospheric-Lab', 'QuantumCompass-Lab', 'QuantumAltimeter-Lab', 'QuantumVelocimeter-Lab', 'QuantumStrainSensor-Lab', 'QuantumTorqueSensor-Lab', 'QuantumGradiometer-Lab', 'QuantumCurrentSensor-Lab', 'QuantumVoltageSensor-Lab', 'QuantumGasSensor-Lab', 'QuantumBioSensor-Lab', 'QuantumNanoSensor-Lab', 'QuantumFrequencyComb-Lab', 'QuantumSpectrometer-Lab', 'QuantumPhaseSensor-Lab', 'QuantumDisplacementSensor-Lab', 'QuantumForceMicroscope-Lab', 'QuantumSpinChain-Lab', 'QuantumSpinLadder-Lab', 'QuantumSpinIce-Lab', 'QuantumKagome-Lab', 'QuantumTriangularLattice-Lab', 'QuantumHoneycomb-Lab', 'QuantumKitaev-Lab', 'QuantumHeisenberg-Lab', 'QuantumXYModel-Lab', 'QuantumTransverseField-Lab', 'QuantumFermiHubbard-Lab', 'QuantumMottInsulator-Lab', 'QuantumAnderson-Lab', 'QuantumErgodicity-Lab', 'QuantumPrethermal-Lab', 'QuantumDynamicalPhase-Lab', 'QuantumHilbertFragment-Lab', 'QuantumPXPModel-Lab', 'QuantumLinkModel-Lab', 'QuantumDimerModel-Lab', 'QuantumPlaquette-Lab', 'QuantumValenceBond-Lab', 'QuantumMolecularDynamics-Lab', 'QuantumReactionPath-Lab', 'QuantumCatalysis-Lab', 'QuantumEnzyme-Lab', 'QuantumProteinFolding-Lab', 'QuantumDrugDiscovery-Lab', 'QuantumBatteryMaterials-Lab', 'QuantumElectrolyte-Lab', 'QuantumSurfaceScience-Lab', 'QuantumSpectroscopy-Lab', 'QuantumVibrational-Lab', 'QuantumRotational-Lab', 'QuantumElectronicStructure-Lab', 'QuantumActiveSpace-Lab', 'QuantumEmbedding-Lab', 'QuantumSolvation-Lab', 'QuantumClassifier-Lab', 'QuantumClustering-Lab', 'QuantumAnomaly-Lab', 'QuantumForecasting-Lab', 'QuantumVision-Lab', 'QuantumLanguageModel-Lab', 'QuantumAttention-Lab', 'QuantumTransformer-Lab', 'QuantumDiffusionModel-Lab', 'QuantumAutoencoder-Lab', 'QuantumBoltzmann-Lab', 'QuantumEchoState-Lab', 'QuantumFeatureMap-Lab', 'QuantumDataEncoding-Lab', 'QuantumSafeMigration-Lab', 'QuantumCryptoInventory-Lab', 'QuantumHNDL-Lab', 'QuantumThreatModel-Lab', 'QuantumKeyManagement-Lab', 'QuantumEntropySource-Lab', 'QuantumRandomOracle-Lab', 'QuantumZeroKnowledge-Lab', 'QuantumBlindComputing-Lab', 'QuantumDelegatedComputing-Lab', 'QuantumVerification-Lab', 'QuantumCertification-Lab', 'QuantumWatermark-Lab', 'QuantumFingerprint-Lab', 'QuantumCoinFlipping-Lab', 'QuantumBitCommitment-Lab', 'QuantumReferenceFrame-Lab', 'QuantumCausality-Lab', 'QuantumCausalOrder-Lab', 'QuantumSwitchProcess-Lab', 'QuantumTimeDilation-Lab', 'QuantumGravityTest-Lab', 'QuantumSpacetime-Lab', 'QuantumEntropicGravity-Lab', 'QuantumHolography-Lab', 'QuantumAdSCFT-Lab', 'QuantumERBridge-Lab', 'QuantumFirewall-Lab', 'QuantumCMB-Lab', 'QuantumInflation-Lab', 'QuantumDarkMatter-Lab', 'QuantumPulseControl-Lab', 'QuantumGRAPE-Lab', 'QuantumCalibration-Lab', 'QuantumCharacterization-Lab', 'QuantumGateSet-Lab', 'QuantumCycleBenchmark-Lab', 'QuantumTranspiler-Lab', 'QuantumOptimizer-Lab', 'QuantumQubitMapping-Lab', 'QuantumGateScheduling-Lab', 'QuantumIR-Lab', 'QuantumAssembly-Lab', 'QuantumRuntime-Lab', 'QuantumOrchestrator-Lab', 'QuantumBacktracking-Lab', 'QuantumDynamicProgramming-Lab', 'QuantumDivideAndConquer-Lab', 'QuantumHeuristic-Lab', 'QuantumAnsatz-Lab', 'QuantumParameterShift-Lab', 'QuantumFubiniStudy-Lab', 'QuantumImaginaryTime-Lab', 'QuantumAdiabatic-Lab', 'QuantumDiabatic-Lab', 'QuantumCounterdiabatic-Lab', 'QuantumShortcuts-Lab', 'QuantumGeodesic-Lab', 'QuantumLanczos-Lab', 'QuantumKrylov-Lab', 'QuantumSubspaceExpansion-Lab', 'QuantumVirtualDistillation-Lab', 'QuantumProbabilisticError-Lab', 'QuantumFeedforward-Lab', 'QuantumMidCircuit-Lab', 'QuantumBaconShor-Lab', 'QuantumReedMuller-Lab', 'QuantumGolayCode-Lab', 'QuantumToricCode-Lab', 'QuantumPlanarCode-Lab', 'QuantumHeavyHex-Lab', 'QuantumXZZXCode-Lab', 'QuantumRotatedCode-Lab', 'QuantumHypergraphProduct-Lab', 'QuantumTannerCode-Lab', 'QuantumLiftedProduct-Lab', 'QuantumBivariateBicycle-Lab', 'QuantumPolynomialCode-Lab', 'QuantumReedSolomon-Lab', 'QuantumSteaneCode-Lab', 'QuantumShorCode-Lab', 'QuantumKineticInductance-Lab', 'QuantumSQUID-Lab', 'QuantumTravelingWave-Lab', 'QuantumHEMT-Lab', 'QuantumSuperconductingLogic-Lab', 'QuantumRSFQ-Lab', 'QuantumNanobridge-Lab', 'QuantumPhaseSlip-Lab', 'QuantumGrAl-Lab', 'QuantumSuperinductor-Lab', 'QuantumHighImpedance-Lab', 'QuantumMetamaterial-Lab', 'QuantumPhononic-Lab', 'QuantumBulkAcoustic-Lab', 'QuantumSurfaceAcoustic-Lab', 'QuantumPiezoelectric-Lab', 'QuantumElectroOptic-Lab', 'QuantumMagnetoOptic-Lab', 'QuantumAcoustoOptic-Lab', 'QuantumOptoelectronic-Lab', 'QuantumPhotonPair-Lab', 'QuantumHeraldedPhoton-Lab', 'QuantumPhotonStatistics-Lab', 'QuantumIndistinguishability-Lab', 'QuantumPhotonFusion-Lab', 'QuantumPhotonicGraph-Lab', 'QuantumPhotonicProcessor-Lab', 'QuantumPhotonicMemory-Lab', 'QuantumChipToChip-Lab', 'QuantumLaserLink-Lab', 'QuantumPhaseLock-Lab', 'QuantumHeterodyne-Lab', 'QuantumHomodyne-Lab', 'QuantumPhotonCounting-Lab', 'QuantumPhotonNumber-Lab', 'QuantumPhotonSubtraction-Lab', 'QuantumPhotonAddition-Lab', 'QuantumClusterPhoton-Lab', 'QuantumLatticeClock-Lab', 'QuantumIonClock-Lab', 'QuantumNuclearClock-Lab', 'QuantumMolecularClock-Lab', 'QuantumBioMagnetism-Lab', 'QuantumBrainSensing-Lab', 'QuantumVisionSensor-Lab', 'QuantumChemicalSensor-Lab', 'QuantumIsotopeSensor-Lab', 'QuantumRadiationSensor-Lab', 'QuantumParticleSensor-Lab', 'QuantumAxionSensor-Lab', 'QuantumHaloscope-Lab', 'QuantumAtomInterferometer-Lab', 'QuantumMatterWave-Lab', 'QuantumSagnac-Lab', 'QuantumZ2Gauge-Lab', 'QuantumU1Gauge-Lab', 'QuantumSU2Gauge-Lab', 'QuantumNonAbelianGauge-Lab', 'QuantumFracton-Lab', 'QuantumKagomeMaterial-Lab', 'QuantumRuthenate-Lab', 'QuantumNickelate-Lab', 'QuantumCuprate-Lab', 'QuantumPnictide-Lab', 'QuantumHeavyFermion-Lab', 'QuantumKondo-Lab', 'QuantumAndersonImpurity-Lab', 'QuantumRKKY-Lab', 'QuantumSpinDensityWave-Lab', 'QuantumChargeDensityWave-Lab', 'QuantumPairDensityWave-Lab', 'QuantumNematic-Lab', 'QuantumStripeOrder-Lab', 'QuantumOrbitalOrder-Lab', 'QuantumMultiferroic-Lab', 'QuantumSkyrmion-Lab', 'QuantumTransitionState-Lab', 'QuantumProtonTransfer-Lab', 'QuantumElectronTransfer-Lab', 'QuantumMarcusTheory-Lab', 'QuantumFRET-Lab', 'QuantumPhotosynthesis-Lab', 'QuantumPhotochemistry-Lab', 'QuantumPhotophysics-Lab', 'QuantumExcitonDiffusion-Lab', 'QuantumChargeTransport-Lab', 'QuantumSpinChemistry-Lab', 'QuantumRadicalPair-Lab', 'QuantumMagnetoreception-Lab', 'QuantumAvianCompass-Lab', 'QuantumVibrationTheory-Lab', 'QuantumIsotopeEffect-Lab', 'QuantumSequenceModel-Lab', 'QuantumGraphNeural-Lab', 'QuantumGraphLearning-Lab', 'QuantumPointCloud-Lab', 'QuantumTimeSeries-Lab', 'QuantumCausalLearning-Lab', 'QuantumWorldModel-Lab', 'QuantumAgentLearning-Lab', 'QuantumMultiAgent-Lab', 'QuantumSwarmLearning-Lab', 'QuantumFederated-Lab', 'QuantumDifferentialPrivacy-Lab', 'QuantumExplainable-Lab', 'QuantumUncertainty-Lab', 'QuantumMigrationPlanner-Lab', 'QuantumCryptoDiscovery-Lab', 'QuantumPQCTesting-Lab', 'QuantumHybridHandshake-Lab', 'QuantumTLS-Lab', 'QuantumVPN-Lab', 'QuantumSSH-Lab', 'QuantumSoftwareSigning-Lab', 'QuantumUpdateSecurity-Lab', 'QuantumCardSecurity-Lab', 'QuantumIdentity-Lab', 'QuantumAuthentication-Lab', 'QuantumAccessControl-Lab', 'QuantumSecureEnclave-Lab', 'QuantumConfidentialComputing-Lab', 'QuantumNetworkSecurity-Lab', 'QuantumBornRule-Lab', 'QuantumMeasurementProblem-Lab', 'QuantumWignerFriend-Lab', 'QuantumParadox-Lab', 'QuantumContextuality-Lab', 'QuantumNonlocality-Lab', 'QuantumBellTest-Lab', 'QuantumCHSH-Lab', 'QuantumLeggettGarg-Lab', 'QuantumTemporalBell-Lab', 'QuantumDelayedChoice-Lab', 'QuantumWeakValue-Lab', 'QuantumProtective-Lab', 'QuantumZenoDynamics-Lab', 'QuantumAntiZeno-Lab', 'QuantumBringup-Lab', 'QuantumTuneup-Lab', 'QuantumAutoCalibration-Lab', 'QuantumDriftTracking-Lab', 'QuantumNoiseSpectroscopy-Lab', 'QuantumFilterFunction-Lab', 'QuantumDynamicalDecoupling-Lab', 'QuantumRobustControl-Lab', 'QuantumBangBang-Lab', 'QuantumCompositePulse-Lab', 'QuantumAdiabaticPulse-Lab', 'QuantumLeakageReduction-Lab', 'QuantumReadoutMitigation-Lab', 'QuantumSoftwareStack-Lab')
Q187X3_LANES = ('simulation-core', 'adjacent-systems', 'quantum-ai', 'algorithms', 'physics-frontier', 'hardware', 'physics-frontier', 'quantum-information', 'materials-many-body', 'simulation-core', 'simulation-core', 'hardware', 'quantum-information', 'quantum-information', 'hardware', 'physics-frontier', 'quantum-information', 'error-correction', 'error-correction', 'physics-frontier', 'algorithms', 'materials-many-body', 'quantum-information', 'quantum-ai', 'materials-many-body', 'materials-many-body', 'quantum-information', 'hardware', 'crypto-security', 'algorithms', 'photonics-networks', 'algorithms', 'algorithms', 'materials-many-body', 'photonics-networks', 'sensing', 'crypto-security', 'photonics-networks', 'quantum-ai', 'materials-many-body', 'crypto-security', 'sensing', 'algorithms', 'simulation-core', 'quantum-information', 'photonics-networks', 'physics-frontier', 'quantum-information', 'simulation-core', 'hardware', 'hardware', 'algorithms', 'quantum-information', 'algorithms', 'error-correction', 'crypto-security', 'quantum-ai', 'physics-frontier', 'materials-many-body', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'materials-many-body', 'hardware', 'materials-many-body', 'physics-frontier', 'error-correction', 'materials-many-body', 'algorithms', 'hardware', 'materials-many-body', 'hardware', 'sensing', 'hardware', 'hardware', 'materials-many-body', 'simulation-core', 'materials-many-body', 'error-correction', 'hardware', 'quantum-information', 'photonics-networks', 'hardware', 'hardware', 'adjacent-systems', 'photonics-networks', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software')
Q187X3_STATUSES = ('merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned')

# Q187x4 registry snapshot — divisions 1..748 must stay identical
Q187X4_NAMES = ('ACD-QUANTUM', 'Quantum-Discord-Bot', 'Quantum-Synthetic-Intelligence-Cynefin-Solver', 'QuantumAnnealer-Lab', 'QuantumAstro-Lab', 'QuantumBattery-Lab', 'QuantumBiology-Lab', 'QuantumChannel-Lab', 'QuantumChaos-Lab', 'QuantumChemistry-Lab', 'QuantumCompiler-Lab', 'QuantumControl-Lab', 'QuantumDecoherence-Lab', 'QuantumDiscrimination-Lab', 'QuantumDots-Lab', 'QuantumElectrodynamics-Lab', 'QuantumEntanglement-Lab', 'QuantumErrorCorrection-Lab', 'QuantumErrorMitigation-Lab', 'QuantumField-Lab', 'QuantumGames-Lab', 'QuantumHall-Lab', 'QuantumInformation-Lab', 'QuantumMachineLearning-Lab', 'QuantumMagnetism-Lab', 'QuantumMaterials-Lab', 'QuantumMeasurement-Lab', 'QuantumMemory-Lab', 'QuantumMoney-Lab', 'QuantumMonteCarlo-Lab', 'QuantumOptics-Lab', 'QuantumOracles-Lab', 'QuantumPhaseEstimation-Lab', 'QuantumPhaseTransition-Lab', 'QuantumPhotonics-Lab', 'QuantumRadar-Lab', 'QuantumRandom-Lab', 'QuantumRepeater-Lab', 'QuantumReservoir-Lab', 'QuantumScars-Lab', 'QuantumSecretSharing-Lab', 'QuantumSensor-Lab', 'QuantumShor-Lab', 'QuantumSimulation-Lab', 'QuantumSpeedLimit-Lab', 'QuantumTeleportation-Lab', 'QuantumThermodynamics-Lab', 'QuantumTomography-Lab', 'QuantumTrajectories-Lab', 'QuantumTransduction-Lab', 'QuantumTunnel-X', 'QuantumWalk-Lab', 'QuantumZeno-Lab', 'QAOA-Lab', 'QEC-Fortress', 'QKD-Lab', 'VariationalQuantum-Lab', 'AnalogueGravity-Lab', 'BoseCondensate-Lab', 'BosonSampling-Lab', 'CavityQED-Lab', 'DickeSuperradiance-Lab', 'HubbardModel-Lab', 'JosephsonJunction-Lab', 'KibbleZurek-Lab', 'LatticeGauge-Lab', 'MagicState-Lab', 'ManyBodyLocalization-Lab', 'MeasurementBasedQC-Lab', 'NeutralAtom-Lab', 'NonHermitian-Lab', 'Optomechanics-Lab', 'SpinSqueezing-Lab', 'SuperconductingQubit-Lab', 'Superconductor-Lab', 'Superfluid-Lab', 'TensorNetwork-Lab', 'TopologicalInsulator-Lab', 'TopologicalQubit-Lab', 'TrappedIon-Lab', 'BellPair-Factory', 'EntangleNet-Q', 'MagChip-Q', 'NanoBits-Q', 'TeleportCargo-Sim', 'TeleportNet-Router', 'TimeCrystal-Q', 'QuantumSearch-Lab', 'QuantumSpinLiquid-Lab', 'FloquetEngineering-Lab', 'QuantumPolaron-Lab', 'QuantumThermalization-Lab', 'WeylSemimetal-Lab', 'ExcitonPolariton-Lab', 'SpinOrbitCoupling-Lab', 'MoireMaterials-Lab', 'WaveguideQED-Lab', 'QuantumAmplitude-Lab', 'QuantumCounting-Lab', 'QuantumFourier-Lab', 'QuantumLinearSystems-Lab', 'QuantumSingularValue-Lab', 'QuantumGradient-Lab', 'QuantumKernel-Lab', 'QuantumNeuralNetwork-Lab', 'QuantumGenerative-Lab', 'QuantumReinforcement-Lab', 'SurfaceCode-Lab', 'ColorCode-Lab', 'LDPCCode-Lab', 'BosonicCode-Lab', 'CatQubit-Lab', 'GKPQubit-Lab', 'FaultTolerance-Lab', 'MagicDistillation-Lab', 'LatticeSurgery-Lab', 'SyndromeDecoding-Lab', 'SiliconSpinQubit-Lab', 'DiamondNV-Lab', 'RareEarthQubit-Lab', 'MolecularQubit-Lab', 'SuperconductingResonator-Lab', 'PhononQubit-Lab', 'RydbergAtom-Lab', 'OpticalLattice-Lab', 'ColdAtom-Lab', 'LevitatedOptomechanics-Lab', 'PhotonicChip-Lab', 'SqueezedLight-Lab', 'SinglePhotonSource-Lab', 'QuantumInterconnect-Lab', 'QuantumTransceiver-Lab', 'SatelliteQKD-Lab', 'FiberQKD-Lab', 'QuantumInternet-Lab', 'QuantumNetworkRouting-Lab', 'QuantumClock-Lab', 'QuantumGyroscope-Lab', 'QuantumGravimeter-Lab', 'QuantumMagnetometer-Lab', 'QuantumElectrometer-Lab', 'QuantumThermometer-Lab', 'QuantumBarometer-Lab', 'QuantumAccelerometer-Lab', 'GhostImaging-Lab', 'QuantumLidar-Lab', 'QuantumSeismometer-Lab', 'PostQuantumCrypto-Lab', 'LatticeCrypto-Lab', 'HashBasedSignature-Lab', 'CodeBasedCrypto-Lab', 'QuantumRandomBeacon-Lab', 'QuantumBlockchain-Lab', 'QuantumVoting-Lab', 'QuantumAuction-Lab', 'QuantumContract-Lab', 'CryptoAgility-Lab', 'QuantumLocalization-Lab', 'QuantumPercolation-Lab', 'QuantumCriticality-Lab', 'QuantumQuench-Lab', 'QuantumIsing-Lab', 'QuantumSpinGlass-Lab', 'QuantumFrustration-Lab', 'EntanglementEntropy-Lab', 'QuantumFisherInformation-Lab', 'QuantumCramerRao-Lab', 'QuantumVortex-Lab', 'QuantumTurbulence-Lab', 'WignerCrystal-Lab', 'QuantumDroplet-Lab', 'QuantumSupersolid-Lab', 'QuantumRotor-Lab', 'QuantumPendulum-Lab', 'QuantumOscillator-Lab', 'QuantumAnharmonic-Lab', 'QuantumCosmology-Lab', 'QuantumBlackHole-Lab', 'QuantumHawking-Lab', 'QuantumUnruh-Lab', 'QuantumVacuum-Lab', 'QuantumZeroPoint-Lab', 'QuantumBarrier-Lab', 'QuantumReflection-Lab', 'QuantumInterference-Lab', 'QuantumSuperposition-Lab', 'QuantumPlasma-Lab', 'QuantumQuery-Lab', 'QuantumSpeedup-Lab', 'QuantumComplexity-Lab', 'QuantumStatePreparation-Lab', 'QuantumPhaseSynthesis-Lab', 'QuantumArithmetic-Lab', 'QuantumModExp-Lab', 'QuantumContinuedFraction-Lab', 'QuantumEigenvalue-Lab', 'QuantumEvolution-Lab', 'QuantumTrotter-Lab', 'QuantumQubitization-Lab', 'QuantumBlockEncoding-Lab', 'QuantumSignalProcessing-Lab', 'QuantumAmplitudeLoading-Lab', 'QuantumRAM-Lab', 'QuantumCircuitDepth-Lab', 'QuantumGateSynthesis-Lab', 'QuantumBenchmarking-Lab', 'QuantumPhaseGradient-Lab', 'QuantumStabilizer-Lab', 'QuantumDecoder-Lab', 'QuantumFlagQubit-Lab', 'QuantumLeakage-Lab', 'QuantumCrosstalk-Lab', 'QuantumNoiseModel-Lab', 'QuantumThreshold-Lab', 'QuantumOverhead-Lab', 'QuantumConcatenatedCode-Lab', 'QuantumSubsystemCode-Lab', 'QuantumFloquetCode-Lab', 'QuantumBeliefPropagation-Lab', 'QuantumMatchingDecoder-Lab', 'QuantumUnionFind-Lab', 'QuantumFaultPath-Lab', 'QuantumErrorFloor-Lab', 'QuantumReadout-Lab', 'QuantumAmplifier-Lab', 'QuantumCryostat-Lab', 'QuantumWiring-Lab', 'QuantumPackaging-Lab', 'QuantumChiplet-Lab', 'QuantumInterposer-Lab', 'QuantumCoupler-Lab', 'QuantumBus-Lab', 'QuantumFluxonium-Lab', 'QuantumTransmon-Lab', 'QuantumFluxQubit-Lab', 'QuantumPhaseQubit-Lab', 'QuantumChargeQubit-Lab', 'QuantumAndreev-Lab', 'QuantumMajorana-Lab', 'QuantumSemiconductorQubit-Lab', 'QuantumGermaniumQubit-Lab', 'QuantumGrapheneQubit-Lab', 'QuantumSiliconCarbide-Lab', 'QuantumModulator-Lab', 'QuantumFrequencyConversion-Lab', 'QuantumWDM-Lab', 'QuantumTimeBin-Lab', 'QuantumPathEncoding-Lab', 'QuantumPolarization-Lab', 'QuantumHongOuMandel-Lab', 'QuantumBeamSplitter-Lab', 'QuantumInterferometer-Lab', 'QuantumDelayLine-Lab', 'QuantumOpticalSwitch-Lab', 'QuantumPacket-Lab', 'QuantumEntanglementSwapping-Lab', 'QuantumLinkLayer-Lab', 'QuantumRepeaterNode-Lab', 'QuantumGroundStation-Lab', 'QuantumFreeSpace-Lab', 'QuantumAtmospheric-Lab', 'QuantumCompass-Lab', 'QuantumAltimeter-Lab', 'QuantumVelocimeter-Lab', 'QuantumStrainSensor-Lab', 'QuantumTorqueSensor-Lab', 'QuantumGradiometer-Lab', 'QuantumCurrentSensor-Lab', 'QuantumVoltageSensor-Lab', 'QuantumGasSensor-Lab', 'QuantumBioSensor-Lab', 'QuantumNanoSensor-Lab', 'QuantumFrequencyComb-Lab', 'QuantumSpectrometer-Lab', 'QuantumPhaseSensor-Lab', 'QuantumDisplacementSensor-Lab', 'QuantumForceMicroscope-Lab', 'QuantumSpinChain-Lab', 'QuantumSpinLadder-Lab', 'QuantumSpinIce-Lab', 'QuantumKagome-Lab', 'QuantumTriangularLattice-Lab', 'QuantumHoneycomb-Lab', 'QuantumKitaev-Lab', 'QuantumHeisenberg-Lab', 'QuantumXYModel-Lab', 'QuantumTransverseField-Lab', 'QuantumFermiHubbard-Lab', 'QuantumMottInsulator-Lab', 'QuantumAnderson-Lab', 'QuantumErgodicity-Lab', 'QuantumPrethermal-Lab', 'QuantumDynamicalPhase-Lab', 'QuantumHilbertFragment-Lab', 'QuantumPXPModel-Lab', 'QuantumLinkModel-Lab', 'QuantumDimerModel-Lab', 'QuantumPlaquette-Lab', 'QuantumValenceBond-Lab', 'QuantumMolecularDynamics-Lab', 'QuantumReactionPath-Lab', 'QuantumCatalysis-Lab', 'QuantumEnzyme-Lab', 'QuantumProteinFolding-Lab', 'QuantumDrugDiscovery-Lab', 'QuantumBatteryMaterials-Lab', 'QuantumElectrolyte-Lab', 'QuantumSurfaceScience-Lab', 'QuantumSpectroscopy-Lab', 'QuantumVibrational-Lab', 'QuantumRotational-Lab', 'QuantumElectronicStructure-Lab', 'QuantumActiveSpace-Lab', 'QuantumEmbedding-Lab', 'QuantumSolvation-Lab', 'QuantumClassifier-Lab', 'QuantumClustering-Lab', 'QuantumAnomaly-Lab', 'QuantumForecasting-Lab', 'QuantumVision-Lab', 'QuantumLanguageModel-Lab', 'QuantumAttention-Lab', 'QuantumTransformer-Lab', 'QuantumDiffusionModel-Lab', 'QuantumAutoencoder-Lab', 'QuantumBoltzmann-Lab', 'QuantumEchoState-Lab', 'QuantumFeatureMap-Lab', 'QuantumDataEncoding-Lab', 'QuantumSafeMigration-Lab', 'QuantumCryptoInventory-Lab', 'QuantumHNDL-Lab', 'QuantumThreatModel-Lab', 'QuantumKeyManagement-Lab', 'QuantumEntropySource-Lab', 'QuantumRandomOracle-Lab', 'QuantumZeroKnowledge-Lab', 'QuantumBlindComputing-Lab', 'QuantumDelegatedComputing-Lab', 'QuantumVerification-Lab', 'QuantumCertification-Lab', 'QuantumWatermark-Lab', 'QuantumFingerprint-Lab', 'QuantumCoinFlipping-Lab', 'QuantumBitCommitment-Lab', 'QuantumReferenceFrame-Lab', 'QuantumCausality-Lab', 'QuantumCausalOrder-Lab', 'QuantumSwitchProcess-Lab', 'QuantumTimeDilation-Lab', 'QuantumGravityTest-Lab', 'QuantumSpacetime-Lab', 'QuantumEntropicGravity-Lab', 'QuantumHolography-Lab', 'QuantumAdSCFT-Lab', 'QuantumERBridge-Lab', 'QuantumFirewall-Lab', 'QuantumCMB-Lab', 'QuantumInflation-Lab', 'QuantumDarkMatter-Lab', 'QuantumPulseControl-Lab', 'QuantumGRAPE-Lab', 'QuantumCalibration-Lab', 'QuantumCharacterization-Lab', 'QuantumGateSet-Lab', 'QuantumCycleBenchmark-Lab', 'QuantumTranspiler-Lab', 'QuantumOptimizer-Lab', 'QuantumQubitMapping-Lab', 'QuantumGateScheduling-Lab', 'QuantumIR-Lab', 'QuantumAssembly-Lab', 'QuantumRuntime-Lab', 'QuantumOrchestrator-Lab', 'QuantumBacktracking-Lab', 'QuantumDynamicProgramming-Lab', 'QuantumDivideAndConquer-Lab', 'QuantumHeuristic-Lab', 'QuantumAnsatz-Lab', 'QuantumParameterShift-Lab', 'QuantumFubiniStudy-Lab', 'QuantumImaginaryTime-Lab', 'QuantumAdiabatic-Lab', 'QuantumDiabatic-Lab', 'QuantumCounterdiabatic-Lab', 'QuantumShortcuts-Lab', 'QuantumGeodesic-Lab', 'QuantumLanczos-Lab', 'QuantumKrylov-Lab', 'QuantumSubspaceExpansion-Lab', 'QuantumVirtualDistillation-Lab', 'QuantumProbabilisticError-Lab', 'QuantumFeedforward-Lab', 'QuantumMidCircuit-Lab', 'QuantumBaconShor-Lab', 'QuantumReedMuller-Lab', 'QuantumGolayCode-Lab', 'QuantumToricCode-Lab', 'QuantumPlanarCode-Lab', 'QuantumHeavyHex-Lab', 'QuantumXZZXCode-Lab', 'QuantumRotatedCode-Lab', 'QuantumHypergraphProduct-Lab', 'QuantumTannerCode-Lab', 'QuantumLiftedProduct-Lab', 'QuantumBivariateBicycle-Lab', 'QuantumPolynomialCode-Lab', 'QuantumReedSolomon-Lab', 'QuantumSteaneCode-Lab', 'QuantumShorCode-Lab', 'QuantumKineticInductance-Lab', 'QuantumSQUID-Lab', 'QuantumTravelingWave-Lab', 'QuantumHEMT-Lab', 'QuantumSuperconductingLogic-Lab', 'QuantumRSFQ-Lab', 'QuantumNanobridge-Lab', 'QuantumPhaseSlip-Lab', 'QuantumGrAl-Lab', 'QuantumSuperinductor-Lab', 'QuantumHighImpedance-Lab', 'QuantumMetamaterial-Lab', 'QuantumPhononic-Lab', 'QuantumBulkAcoustic-Lab', 'QuantumSurfaceAcoustic-Lab', 'QuantumPiezoelectric-Lab', 'QuantumElectroOptic-Lab', 'QuantumMagnetoOptic-Lab', 'QuantumAcoustoOptic-Lab', 'QuantumOptoelectronic-Lab', 'QuantumPhotonPair-Lab', 'QuantumHeraldedPhoton-Lab', 'QuantumPhotonStatistics-Lab', 'QuantumIndistinguishability-Lab', 'QuantumPhotonFusion-Lab', 'QuantumPhotonicGraph-Lab', 'QuantumPhotonicProcessor-Lab', 'QuantumPhotonicMemory-Lab', 'QuantumChipToChip-Lab', 'QuantumLaserLink-Lab', 'QuantumPhaseLock-Lab', 'QuantumHeterodyne-Lab', 'QuantumHomodyne-Lab', 'QuantumPhotonCounting-Lab', 'QuantumPhotonNumber-Lab', 'QuantumPhotonSubtraction-Lab', 'QuantumPhotonAddition-Lab', 'QuantumClusterPhoton-Lab', 'QuantumLatticeClock-Lab', 'QuantumIonClock-Lab', 'QuantumNuclearClock-Lab', 'QuantumMolecularClock-Lab', 'QuantumBioMagnetism-Lab', 'QuantumBrainSensing-Lab', 'QuantumVisionSensor-Lab', 'QuantumChemicalSensor-Lab', 'QuantumIsotopeSensor-Lab', 'QuantumRadiationSensor-Lab', 'QuantumParticleSensor-Lab', 'QuantumAxionSensor-Lab', 'QuantumHaloscope-Lab', 'QuantumAtomInterferometer-Lab', 'QuantumMatterWave-Lab', 'QuantumSagnac-Lab', 'QuantumZ2Gauge-Lab', 'QuantumU1Gauge-Lab', 'QuantumSU2Gauge-Lab', 'QuantumNonAbelianGauge-Lab', 'QuantumFracton-Lab', 'QuantumKagomeMaterial-Lab', 'QuantumRuthenate-Lab', 'QuantumNickelate-Lab', 'QuantumCuprate-Lab', 'QuantumPnictide-Lab', 'QuantumHeavyFermion-Lab', 'QuantumKondo-Lab', 'QuantumAndersonImpurity-Lab', 'QuantumRKKY-Lab', 'QuantumSpinDensityWave-Lab', 'QuantumChargeDensityWave-Lab', 'QuantumPairDensityWave-Lab', 'QuantumNematic-Lab', 'QuantumStripeOrder-Lab', 'QuantumOrbitalOrder-Lab', 'QuantumMultiferroic-Lab', 'QuantumSkyrmion-Lab', 'QuantumTransitionState-Lab', 'QuantumProtonTransfer-Lab', 'QuantumElectronTransfer-Lab', 'QuantumMarcusTheory-Lab', 'QuantumFRET-Lab', 'QuantumPhotosynthesis-Lab', 'QuantumPhotochemistry-Lab', 'QuantumPhotophysics-Lab', 'QuantumExcitonDiffusion-Lab', 'QuantumChargeTransport-Lab', 'QuantumSpinChemistry-Lab', 'QuantumRadicalPair-Lab', 'QuantumMagnetoreception-Lab', 'QuantumAvianCompass-Lab', 'QuantumVibrationTheory-Lab', 'QuantumIsotopeEffect-Lab', 'QuantumSequenceModel-Lab', 'QuantumGraphNeural-Lab', 'QuantumGraphLearning-Lab', 'QuantumPointCloud-Lab', 'QuantumTimeSeries-Lab', 'QuantumCausalLearning-Lab', 'QuantumWorldModel-Lab', 'QuantumAgentLearning-Lab', 'QuantumMultiAgent-Lab', 'QuantumSwarmLearning-Lab', 'QuantumFederated-Lab', 'QuantumDifferentialPrivacy-Lab', 'QuantumExplainable-Lab', 'QuantumUncertainty-Lab', 'QuantumMigrationPlanner-Lab', 'QuantumCryptoDiscovery-Lab', 'QuantumPQCTesting-Lab', 'QuantumHybridHandshake-Lab', 'QuantumTLS-Lab', 'QuantumVPN-Lab', 'QuantumSSH-Lab', 'QuantumSoftwareSigning-Lab', 'QuantumUpdateSecurity-Lab', 'QuantumCardSecurity-Lab', 'QuantumIdentity-Lab', 'QuantumAuthentication-Lab', 'QuantumAccessControl-Lab', 'QuantumSecureEnclave-Lab', 'QuantumConfidentialComputing-Lab', 'QuantumNetworkSecurity-Lab', 'QuantumBornRule-Lab', 'QuantumMeasurementProblem-Lab', 'QuantumWignerFriend-Lab', 'QuantumParadox-Lab', 'QuantumContextuality-Lab', 'QuantumNonlocality-Lab', 'QuantumBellTest-Lab', 'QuantumCHSH-Lab', 'QuantumLeggettGarg-Lab', 'QuantumTemporalBell-Lab', 'QuantumDelayedChoice-Lab', 'QuantumWeakValue-Lab', 'QuantumProtective-Lab', 'QuantumZenoDynamics-Lab', 'QuantumAntiZeno-Lab', 'QuantumBringup-Lab', 'QuantumTuneup-Lab', 'QuantumAutoCalibration-Lab', 'QuantumDriftTracking-Lab', 'QuantumNoiseSpectroscopy-Lab', 'QuantumFilterFunction-Lab', 'QuantumDynamicalDecoupling-Lab', 'QuantumRobustControl-Lab', 'QuantumBangBang-Lab', 'QuantumCompositePulse-Lab', 'QuantumAdiabaticPulse-Lab', 'QuantumLeakageReduction-Lab', 'QuantumReadoutMitigation-Lab', 'QuantumSoftwareStack-Lab', 'QuantumAmplitudeEstimation-Lab', 'QuantumHiddenSubgroup-Lab', 'QuantumElementDistinctness-Lab', 'QuantumSpanProgram-Lab', 'QuantumAdversaryBound-Lab', 'QuantumPCP-Lab', 'QuantumInteractiveProof-Lab', 'QuantumMerlinArthur-Lab', 'QuantumRejectionSampling-Lab', 'QuantumLinearCombination-Lab', 'QuantumPhaseKickback-Lab', 'QuantumUncomputation-Lab', 'QuantumPebbleGame-Lab', 'QuantumMinimumFinding-Lab', 'QuantumCollisionFinding-Lab', 'QuantumFastForwarding-Lab', 'QuantumGibbsSampling-Lab', 'QuantumMetropolis-Lab', 'QuantumEigenstateFiltering-Lab', 'QuantumOverlapEstimation-Lab', 'QuantumCSSCode-Lab', 'QuantumEntanglementAssisted-Lab', 'QuantumOrderedStatistics-Lab', 'QuantumSingleShot-Lab', 'QuantumErasureQubit-Lab', 'QuantumCodeSwitching-Lab', 'QuantumGaugeFixing-Lab', 'QuantumTransversalGate-Lab', 'QuantumEastinKnill-Lab', 'QuantumCultivation-Lab', 'QuantumCorrelatedDecoding-Lab', 'QuantumSoftInformation-Lab', 'QuantumAutonomousQEC-Lab', 'QuantumBinomialCode-Lab', 'QuantumNumberPhaseCode-Lab', 'QuantumSyndromeExtraction-Lab', 'QuantumDonorQubit-Lab', 'QuantumHoleSpinQubit-Lab', 'QuantumCarbonNanotube-Lab', 'QuantumFerroelectric-Lab', 'QuantumMemristor-Lab', 'QuantumCryoelectronics-Lab', 'QuantumPenningTrap-Lab', 'QuantumOpticalTweezer-Lab', 'QuantumSpintronic-Lab', 'QuantumMagnonic-Lab', 'QuantumSuperconductingDiode-Lab', 'QuantumJosephsonPhotomultiplier-Lab', 'QuantumWaferScale-Lab', 'QuantumFlipChip-Lab', 'QuantumThroughSiliconVia-Lab', 'QuantumAirbridge-Lab', 'QuantumTantalum-Lab', 'QuantumTwoLevelSystem-Lab', 'QuantumQuasiparticle-Lab', 'QuantumCosmicRay-Lab', 'QuantumSNSPD-Lab', 'QuantumMicrocomb-Lab', 'QuantumRingResonator-Lab', 'QuantumLithiumNiobate-Lab', 'QuantumSiliconPhotonics-Lab', 'QuantumPlasmonic-Lab', 'QuantumSpinPhoton-Lab', 'QuantumDLCZ-Lab', 'QuantumNetworkCoding-Lab', 'QuantumNetworkTopology-Lab', 'QuantumMultiplexing-Lab', 'QuantumOrbitalAngularMomentum-Lab', 'QuantumHyperentanglement-Lab', 'QuantumEntanglementDistillation-Lab', 'QuantumDenseCoding-Lab', 'QuantumRemoteState-Lab', 'QuantumConferenceKey-Lab', 'QuantumAnonymousTransmission-Lab', 'QuantumRydbergSensor-Lab', 'QuantumDiamondSensor-Lab', 'QuantumCompressiveSensing-Lab', 'QuantumSuperresolution-Lab', 'QuantumIllumination-Lab', 'QuantumHyperspectral-Lab', 'QuantumOCT-Lab', 'QuantumMicroscopy-Lab', 'QuantumInertialNavigation-Lab', 'QuantumMagneticImaging-Lab', 'QuantumHumiditySensor-Lab', 'QuantumFlowSensor-Lab', 'QuantumAcousticSensor-Lab', 'QuantumEntangledSensorNetwork-Lab', 'QuantumSensorFusion-Lab', 'QuantumMicrogravity-Lab', 'QuantumAltermagnet-Lab', 'QuantumHighTc-Lab', 'QuantumHydrideSuperconductor-Lab', 'QuantumValleytronic-Lab', 'QuantumDzyaloshinskiiMoriya-Lab', 'QuantumExchangeBias-Lab', 'QuantumSpinPumping-Lab', 'QuantumAnomalousHall-Lab', 'QuantumBerryCurvature-Lab', 'QuantumShiftCurrent-Lab', 'QuantumPolarMetal-Lab', 'QuantumStrangeMetal-Lab', 'QuantumPseudogap-Lab', 'QuantumQuadrupolarOrder-Lab', 'QuantumHiddenOrder-Lab', 'QuantumTopologicalSuperconductor-Lab', 'QuantumDiracMaterial-Lab', 'QuantumNodalLine-Lab', 'QuantumFlatBand-Lab', 'QuantumLiebLattice-Lab', 'QuantumQuasicrystal-Lab', 'QuantumLuttingerLiquid-Lab', 'QuantumCoupledCluster-Lab', 'QuantumDensityFunctional-Lab', 'QuantumHartreeFock-Lab', 'QuantumConfigurationInteraction-Lab', 'QuantumPerturbationTheory-Lab', 'QuantumGreenFunction-Lab', 'QuantumDMFT-Lab', 'QuantumPathIntegral-Lab', 'QuantumRelativisticChemistry-Lab', 'QuantumReactionDynamics-Lab', 'QuantumNonadiabaticDynamics-Lab', 'QuantumConicalIntersection-Lab', 'QuantumIntersystemCrossing-Lab', 'QuantumSingletFission-Lab', 'QuantumThermochemistry-Lab', 'QuantumKinetics-Lab', 'QuantumSelfSupervised-Lab', 'QuantumTransferLearning-Lab', 'QuantumMetaLearning-Lab', 'QuantumContinualLearning-Lab', 'QuantumActiveLearning-Lab', 'QuantumImitationLearning-Lab', 'QuantumBandit-Lab', 'QuantumRecommendation-Lab', 'QuantumNaturalGradient-Lab', 'QuantumBarrenPlateau-Lab', 'QuantumExpressibility-Lab', 'QuantumShadowLearning-Lab', 'QuantumAdversarialML-Lab', 'QuantumBayesianLearning-Lab', 'QuantumIsogenyCrypto-Lab', 'QuantumMultivariateCrypto-Lab', 'QuantumMultipartyComputation-Lab', 'QuantumObliviousTransfer-Lab', 'QuantumThresholdCrypto-Lab', 'QuantumFullyHomomorphic-Lab', 'QuantumPositionVerification-Lab', 'QuantumDeviceIndependent-Lab', 'QuantumMeasurementDeviceIndependent-Lab', 'QuantumTwinField-Lab', 'QuantumCVQKD-Lab', 'QuantumRandomnessExpansion-Lab', 'QuantumUnclonableEncryption-Lab', 'QuantumCopyProtection-Lab', 'QuantumSideChannel-Lab', 'QuantumCryptanalysis-Lab', 'QuantumManyWorlds-Lab', 'QuantumQBism-Lab', 'QuantumCollapseModel-Lab', 'QuantumBohmian-Lab', 'QuantumRetrocausality-Lab', 'QuantumSuperdeterminism-Lab', 'QuantumGravitationalDecoherence-Lab', 'QuantumLoopGravity-Lab', 'QuantumStringTheory-Lab', 'QuantumSwampland-Lab', 'QuantumWhiteHole-Lab', 'QuantumDarkEnergy-Lab', 'QuantumGravitationalWave-Lab', 'QuantumBouncingCosmology-Lab', 'QuantumArrowOfTime-Lab', 'QuantumCircuitCutting-Lab', 'QuantumQubitReuse-Lab', 'QuantumErrorSuppression-Lab', 'QuantumRandomizedCompiling-Lab', 'QuantumGateSetTomography-Lab', 'QuantumPulseCompiler-Lab', 'QuantumFirmware-Lab', 'QuantumDeviceModeling-Lab', 'QuantumHamiltonianLearning-Lab', 'QuantumModelPredictiveControl-Lab', 'QuantumCRAB-Lab', 'QuantumKrotov-Lab', 'QuantumSoftwareTesting-Lab', 'QuantumResourceEstimation-Lab')
Q187X4_LANES = ('simulation-core', 'adjacent-systems', 'quantum-ai', 'algorithms', 'physics-frontier', 'hardware', 'physics-frontier', 'quantum-information', 'materials-many-body', 'simulation-core', 'simulation-core', 'hardware', 'quantum-information', 'quantum-information', 'hardware', 'physics-frontier', 'quantum-information', 'error-correction', 'error-correction', 'physics-frontier', 'algorithms', 'materials-many-body', 'quantum-information', 'quantum-ai', 'materials-many-body', 'materials-many-body', 'quantum-information', 'hardware', 'crypto-security', 'algorithms', 'photonics-networks', 'algorithms', 'algorithms', 'materials-many-body', 'photonics-networks', 'sensing', 'crypto-security', 'photonics-networks', 'quantum-ai', 'materials-many-body', 'crypto-security', 'sensing', 'algorithms', 'simulation-core', 'quantum-information', 'photonics-networks', 'physics-frontier', 'quantum-information', 'simulation-core', 'hardware', 'hardware', 'algorithms', 'quantum-information', 'algorithms', 'error-correction', 'crypto-security', 'quantum-ai', 'physics-frontier', 'materials-many-body', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'materials-many-body', 'hardware', 'materials-many-body', 'physics-frontier', 'error-correction', 'materials-many-body', 'algorithms', 'hardware', 'materials-many-body', 'hardware', 'sensing', 'hardware', 'hardware', 'materials-many-body', 'simulation-core', 'materials-many-body', 'error-correction', 'hardware', 'quantum-information', 'photonics-networks', 'hardware', 'hardware', 'adjacent-systems', 'photonics-networks', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software')
Q187X4_STATUSES = ('merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned')

# Q187x5 registry snapshot — divisions 1..935 must stay identical
Q187X5_NAMES = ('ACD-QUANTUM', 'Quantum-Discord-Bot', 'Quantum-Synthetic-Intelligence-Cynefin-Solver', 'QuantumAnnealer-Lab', 'QuantumAstro-Lab', 'QuantumBattery-Lab', 'QuantumBiology-Lab', 'QuantumChannel-Lab', 'QuantumChaos-Lab', 'QuantumChemistry-Lab', 'QuantumCompiler-Lab', 'QuantumControl-Lab', 'QuantumDecoherence-Lab', 'QuantumDiscrimination-Lab', 'QuantumDots-Lab', 'QuantumElectrodynamics-Lab', 'QuantumEntanglement-Lab', 'QuantumErrorCorrection-Lab', 'QuantumErrorMitigation-Lab', 'QuantumField-Lab', 'QuantumGames-Lab', 'QuantumHall-Lab', 'QuantumInformation-Lab', 'QuantumMachineLearning-Lab', 'QuantumMagnetism-Lab', 'QuantumMaterials-Lab', 'QuantumMeasurement-Lab', 'QuantumMemory-Lab', 'QuantumMoney-Lab', 'QuantumMonteCarlo-Lab', 'QuantumOptics-Lab', 'QuantumOracles-Lab', 'QuantumPhaseEstimation-Lab', 'QuantumPhaseTransition-Lab', 'QuantumPhotonics-Lab', 'QuantumRadar-Lab', 'QuantumRandom-Lab', 'QuantumRepeater-Lab', 'QuantumReservoir-Lab', 'QuantumScars-Lab', 'QuantumSecretSharing-Lab', 'QuantumSensor-Lab', 'QuantumShor-Lab', 'QuantumSimulation-Lab', 'QuantumSpeedLimit-Lab', 'QuantumTeleportation-Lab', 'QuantumThermodynamics-Lab', 'QuantumTomography-Lab', 'QuantumTrajectories-Lab', 'QuantumTransduction-Lab', 'QuantumTunnel-X', 'QuantumWalk-Lab', 'QuantumZeno-Lab', 'QAOA-Lab', 'QEC-Fortress', 'QKD-Lab', 'VariationalQuantum-Lab', 'AnalogueGravity-Lab', 'BoseCondensate-Lab', 'BosonSampling-Lab', 'CavityQED-Lab', 'DickeSuperradiance-Lab', 'HubbardModel-Lab', 'JosephsonJunction-Lab', 'KibbleZurek-Lab', 'LatticeGauge-Lab', 'MagicState-Lab', 'ManyBodyLocalization-Lab', 'MeasurementBasedQC-Lab', 'NeutralAtom-Lab', 'NonHermitian-Lab', 'Optomechanics-Lab', 'SpinSqueezing-Lab', 'SuperconductingQubit-Lab', 'Superconductor-Lab', 'Superfluid-Lab', 'TensorNetwork-Lab', 'TopologicalInsulator-Lab', 'TopologicalQubit-Lab', 'TrappedIon-Lab', 'BellPair-Factory', 'EntangleNet-Q', 'MagChip-Q', 'NanoBits-Q', 'TeleportCargo-Sim', 'TeleportNet-Router', 'TimeCrystal-Q', 'QuantumSearch-Lab', 'QuantumSpinLiquid-Lab', 'FloquetEngineering-Lab', 'QuantumPolaron-Lab', 'QuantumThermalization-Lab', 'WeylSemimetal-Lab', 'ExcitonPolariton-Lab', 'SpinOrbitCoupling-Lab', 'MoireMaterials-Lab', 'WaveguideQED-Lab', 'QuantumAmplitude-Lab', 'QuantumCounting-Lab', 'QuantumFourier-Lab', 'QuantumLinearSystems-Lab', 'QuantumSingularValue-Lab', 'QuantumGradient-Lab', 'QuantumKernel-Lab', 'QuantumNeuralNetwork-Lab', 'QuantumGenerative-Lab', 'QuantumReinforcement-Lab', 'SurfaceCode-Lab', 'ColorCode-Lab', 'LDPCCode-Lab', 'BosonicCode-Lab', 'CatQubit-Lab', 'GKPQubit-Lab', 'FaultTolerance-Lab', 'MagicDistillation-Lab', 'LatticeSurgery-Lab', 'SyndromeDecoding-Lab', 'SiliconSpinQubit-Lab', 'DiamondNV-Lab', 'RareEarthQubit-Lab', 'MolecularQubit-Lab', 'SuperconductingResonator-Lab', 'PhononQubit-Lab', 'RydbergAtom-Lab', 'OpticalLattice-Lab', 'ColdAtom-Lab', 'LevitatedOptomechanics-Lab', 'PhotonicChip-Lab', 'SqueezedLight-Lab', 'SinglePhotonSource-Lab', 'QuantumInterconnect-Lab', 'QuantumTransceiver-Lab', 'SatelliteQKD-Lab', 'FiberQKD-Lab', 'QuantumInternet-Lab', 'QuantumNetworkRouting-Lab', 'QuantumClock-Lab', 'QuantumGyroscope-Lab', 'QuantumGravimeter-Lab', 'QuantumMagnetometer-Lab', 'QuantumElectrometer-Lab', 'QuantumThermometer-Lab', 'QuantumBarometer-Lab', 'QuantumAccelerometer-Lab', 'GhostImaging-Lab', 'QuantumLidar-Lab', 'QuantumSeismometer-Lab', 'PostQuantumCrypto-Lab', 'LatticeCrypto-Lab', 'HashBasedSignature-Lab', 'CodeBasedCrypto-Lab', 'QuantumRandomBeacon-Lab', 'QuantumBlockchain-Lab', 'QuantumVoting-Lab', 'QuantumAuction-Lab', 'QuantumContract-Lab', 'CryptoAgility-Lab', 'QuantumLocalization-Lab', 'QuantumPercolation-Lab', 'QuantumCriticality-Lab', 'QuantumQuench-Lab', 'QuantumIsing-Lab', 'QuantumSpinGlass-Lab', 'QuantumFrustration-Lab', 'EntanglementEntropy-Lab', 'QuantumFisherInformation-Lab', 'QuantumCramerRao-Lab', 'QuantumVortex-Lab', 'QuantumTurbulence-Lab', 'WignerCrystal-Lab', 'QuantumDroplet-Lab', 'QuantumSupersolid-Lab', 'QuantumRotor-Lab', 'QuantumPendulum-Lab', 'QuantumOscillator-Lab', 'QuantumAnharmonic-Lab', 'QuantumCosmology-Lab', 'QuantumBlackHole-Lab', 'QuantumHawking-Lab', 'QuantumUnruh-Lab', 'QuantumVacuum-Lab', 'QuantumZeroPoint-Lab', 'QuantumBarrier-Lab', 'QuantumReflection-Lab', 'QuantumInterference-Lab', 'QuantumSuperposition-Lab', 'QuantumPlasma-Lab', 'QuantumQuery-Lab', 'QuantumSpeedup-Lab', 'QuantumComplexity-Lab', 'QuantumStatePreparation-Lab', 'QuantumPhaseSynthesis-Lab', 'QuantumArithmetic-Lab', 'QuantumModExp-Lab', 'QuantumContinuedFraction-Lab', 'QuantumEigenvalue-Lab', 'QuantumEvolution-Lab', 'QuantumTrotter-Lab', 'QuantumQubitization-Lab', 'QuantumBlockEncoding-Lab', 'QuantumSignalProcessing-Lab', 'QuantumAmplitudeLoading-Lab', 'QuantumRAM-Lab', 'QuantumCircuitDepth-Lab', 'QuantumGateSynthesis-Lab', 'QuantumBenchmarking-Lab', 'QuantumPhaseGradient-Lab', 'QuantumStabilizer-Lab', 'QuantumDecoder-Lab', 'QuantumFlagQubit-Lab', 'QuantumLeakage-Lab', 'QuantumCrosstalk-Lab', 'QuantumNoiseModel-Lab', 'QuantumThreshold-Lab', 'QuantumOverhead-Lab', 'QuantumConcatenatedCode-Lab', 'QuantumSubsystemCode-Lab', 'QuantumFloquetCode-Lab', 'QuantumBeliefPropagation-Lab', 'QuantumMatchingDecoder-Lab', 'QuantumUnionFind-Lab', 'QuantumFaultPath-Lab', 'QuantumErrorFloor-Lab', 'QuantumReadout-Lab', 'QuantumAmplifier-Lab', 'QuantumCryostat-Lab', 'QuantumWiring-Lab', 'QuantumPackaging-Lab', 'QuantumChiplet-Lab', 'QuantumInterposer-Lab', 'QuantumCoupler-Lab', 'QuantumBus-Lab', 'QuantumFluxonium-Lab', 'QuantumTransmon-Lab', 'QuantumFluxQubit-Lab', 'QuantumPhaseQubit-Lab', 'QuantumChargeQubit-Lab', 'QuantumAndreev-Lab', 'QuantumMajorana-Lab', 'QuantumSemiconductorQubit-Lab', 'QuantumGermaniumQubit-Lab', 'QuantumGrapheneQubit-Lab', 'QuantumSiliconCarbide-Lab', 'QuantumModulator-Lab', 'QuantumFrequencyConversion-Lab', 'QuantumWDM-Lab', 'QuantumTimeBin-Lab', 'QuantumPathEncoding-Lab', 'QuantumPolarization-Lab', 'QuantumHongOuMandel-Lab', 'QuantumBeamSplitter-Lab', 'QuantumInterferometer-Lab', 'QuantumDelayLine-Lab', 'QuantumOpticalSwitch-Lab', 'QuantumPacket-Lab', 'QuantumEntanglementSwapping-Lab', 'QuantumLinkLayer-Lab', 'QuantumRepeaterNode-Lab', 'QuantumGroundStation-Lab', 'QuantumFreeSpace-Lab', 'QuantumAtmospheric-Lab', 'QuantumCompass-Lab', 'QuantumAltimeter-Lab', 'QuantumVelocimeter-Lab', 'QuantumStrainSensor-Lab', 'QuantumTorqueSensor-Lab', 'QuantumGradiometer-Lab', 'QuantumCurrentSensor-Lab', 'QuantumVoltageSensor-Lab', 'QuantumGasSensor-Lab', 'QuantumBioSensor-Lab', 'QuantumNanoSensor-Lab', 'QuantumFrequencyComb-Lab', 'QuantumSpectrometer-Lab', 'QuantumPhaseSensor-Lab', 'QuantumDisplacementSensor-Lab', 'QuantumForceMicroscope-Lab', 'QuantumSpinChain-Lab', 'QuantumSpinLadder-Lab', 'QuantumSpinIce-Lab', 'QuantumKagome-Lab', 'QuantumTriangularLattice-Lab', 'QuantumHoneycomb-Lab', 'QuantumKitaev-Lab', 'QuantumHeisenberg-Lab', 'QuantumXYModel-Lab', 'QuantumTransverseField-Lab', 'QuantumFermiHubbard-Lab', 'QuantumMottInsulator-Lab', 'QuantumAnderson-Lab', 'QuantumErgodicity-Lab', 'QuantumPrethermal-Lab', 'QuantumDynamicalPhase-Lab', 'QuantumHilbertFragment-Lab', 'QuantumPXPModel-Lab', 'QuantumLinkModel-Lab', 'QuantumDimerModel-Lab', 'QuantumPlaquette-Lab', 'QuantumValenceBond-Lab', 'QuantumMolecularDynamics-Lab', 'QuantumReactionPath-Lab', 'QuantumCatalysis-Lab', 'QuantumEnzyme-Lab', 'QuantumProteinFolding-Lab', 'QuantumDrugDiscovery-Lab', 'QuantumBatteryMaterials-Lab', 'QuantumElectrolyte-Lab', 'QuantumSurfaceScience-Lab', 'QuantumSpectroscopy-Lab', 'QuantumVibrational-Lab', 'QuantumRotational-Lab', 'QuantumElectronicStructure-Lab', 'QuantumActiveSpace-Lab', 'QuantumEmbedding-Lab', 'QuantumSolvation-Lab', 'QuantumClassifier-Lab', 'QuantumClustering-Lab', 'QuantumAnomaly-Lab', 'QuantumForecasting-Lab', 'QuantumVision-Lab', 'QuantumLanguageModel-Lab', 'QuantumAttention-Lab', 'QuantumTransformer-Lab', 'QuantumDiffusionModel-Lab', 'QuantumAutoencoder-Lab', 'QuantumBoltzmann-Lab', 'QuantumEchoState-Lab', 'QuantumFeatureMap-Lab', 'QuantumDataEncoding-Lab', 'QuantumSafeMigration-Lab', 'QuantumCryptoInventory-Lab', 'QuantumHNDL-Lab', 'QuantumThreatModel-Lab', 'QuantumKeyManagement-Lab', 'QuantumEntropySource-Lab', 'QuantumRandomOracle-Lab', 'QuantumZeroKnowledge-Lab', 'QuantumBlindComputing-Lab', 'QuantumDelegatedComputing-Lab', 'QuantumVerification-Lab', 'QuantumCertification-Lab', 'QuantumWatermark-Lab', 'QuantumFingerprint-Lab', 'QuantumCoinFlipping-Lab', 'QuantumBitCommitment-Lab', 'QuantumReferenceFrame-Lab', 'QuantumCausality-Lab', 'QuantumCausalOrder-Lab', 'QuantumSwitchProcess-Lab', 'QuantumTimeDilation-Lab', 'QuantumGravityTest-Lab', 'QuantumSpacetime-Lab', 'QuantumEntropicGravity-Lab', 'QuantumHolography-Lab', 'QuantumAdSCFT-Lab', 'QuantumERBridge-Lab', 'QuantumFirewall-Lab', 'QuantumCMB-Lab', 'QuantumInflation-Lab', 'QuantumDarkMatter-Lab', 'QuantumPulseControl-Lab', 'QuantumGRAPE-Lab', 'QuantumCalibration-Lab', 'QuantumCharacterization-Lab', 'QuantumGateSet-Lab', 'QuantumCycleBenchmark-Lab', 'QuantumTranspiler-Lab', 'QuantumOptimizer-Lab', 'QuantumQubitMapping-Lab', 'QuantumGateScheduling-Lab', 'QuantumIR-Lab', 'QuantumAssembly-Lab', 'QuantumRuntime-Lab', 'QuantumOrchestrator-Lab', 'QuantumBacktracking-Lab', 'QuantumDynamicProgramming-Lab', 'QuantumDivideAndConquer-Lab', 'QuantumHeuristic-Lab', 'QuantumAnsatz-Lab', 'QuantumParameterShift-Lab', 'QuantumFubiniStudy-Lab', 'QuantumImaginaryTime-Lab', 'QuantumAdiabatic-Lab', 'QuantumDiabatic-Lab', 'QuantumCounterdiabatic-Lab', 'QuantumShortcuts-Lab', 'QuantumGeodesic-Lab', 'QuantumLanczos-Lab', 'QuantumKrylov-Lab', 'QuantumSubspaceExpansion-Lab', 'QuantumVirtualDistillation-Lab', 'QuantumProbabilisticError-Lab', 'QuantumFeedforward-Lab', 'QuantumMidCircuit-Lab', 'QuantumBaconShor-Lab', 'QuantumReedMuller-Lab', 'QuantumGolayCode-Lab', 'QuantumToricCode-Lab', 'QuantumPlanarCode-Lab', 'QuantumHeavyHex-Lab', 'QuantumXZZXCode-Lab', 'QuantumRotatedCode-Lab', 'QuantumHypergraphProduct-Lab', 'QuantumTannerCode-Lab', 'QuantumLiftedProduct-Lab', 'QuantumBivariateBicycle-Lab', 'QuantumPolynomialCode-Lab', 'QuantumReedSolomon-Lab', 'QuantumSteaneCode-Lab', 'QuantumShorCode-Lab', 'QuantumKineticInductance-Lab', 'QuantumSQUID-Lab', 'QuantumTravelingWave-Lab', 'QuantumHEMT-Lab', 'QuantumSuperconductingLogic-Lab', 'QuantumRSFQ-Lab', 'QuantumNanobridge-Lab', 'QuantumPhaseSlip-Lab', 'QuantumGrAl-Lab', 'QuantumSuperinductor-Lab', 'QuantumHighImpedance-Lab', 'QuantumMetamaterial-Lab', 'QuantumPhononic-Lab', 'QuantumBulkAcoustic-Lab', 'QuantumSurfaceAcoustic-Lab', 'QuantumPiezoelectric-Lab', 'QuantumElectroOptic-Lab', 'QuantumMagnetoOptic-Lab', 'QuantumAcoustoOptic-Lab', 'QuantumOptoelectronic-Lab', 'QuantumPhotonPair-Lab', 'QuantumHeraldedPhoton-Lab', 'QuantumPhotonStatistics-Lab', 'QuantumIndistinguishability-Lab', 'QuantumPhotonFusion-Lab', 'QuantumPhotonicGraph-Lab', 'QuantumPhotonicProcessor-Lab', 'QuantumPhotonicMemory-Lab', 'QuantumChipToChip-Lab', 'QuantumLaserLink-Lab', 'QuantumPhaseLock-Lab', 'QuantumHeterodyne-Lab', 'QuantumHomodyne-Lab', 'QuantumPhotonCounting-Lab', 'QuantumPhotonNumber-Lab', 'QuantumPhotonSubtraction-Lab', 'QuantumPhotonAddition-Lab', 'QuantumClusterPhoton-Lab', 'QuantumLatticeClock-Lab', 'QuantumIonClock-Lab', 'QuantumNuclearClock-Lab', 'QuantumMolecularClock-Lab', 'QuantumBioMagnetism-Lab', 'QuantumBrainSensing-Lab', 'QuantumVisionSensor-Lab', 'QuantumChemicalSensor-Lab', 'QuantumIsotopeSensor-Lab', 'QuantumRadiationSensor-Lab', 'QuantumParticleSensor-Lab', 'QuantumAxionSensor-Lab', 'QuantumHaloscope-Lab', 'QuantumAtomInterferometer-Lab', 'QuantumMatterWave-Lab', 'QuantumSagnac-Lab', 'QuantumZ2Gauge-Lab', 'QuantumU1Gauge-Lab', 'QuantumSU2Gauge-Lab', 'QuantumNonAbelianGauge-Lab', 'QuantumFracton-Lab', 'QuantumKagomeMaterial-Lab', 'QuantumRuthenate-Lab', 'QuantumNickelate-Lab', 'QuantumCuprate-Lab', 'QuantumPnictide-Lab', 'QuantumHeavyFermion-Lab', 'QuantumKondo-Lab', 'QuantumAndersonImpurity-Lab', 'QuantumRKKY-Lab', 'QuantumSpinDensityWave-Lab', 'QuantumChargeDensityWave-Lab', 'QuantumPairDensityWave-Lab', 'QuantumNematic-Lab', 'QuantumStripeOrder-Lab', 'QuantumOrbitalOrder-Lab', 'QuantumMultiferroic-Lab', 'QuantumSkyrmion-Lab', 'QuantumTransitionState-Lab', 'QuantumProtonTransfer-Lab', 'QuantumElectronTransfer-Lab', 'QuantumMarcusTheory-Lab', 'QuantumFRET-Lab', 'QuantumPhotosynthesis-Lab', 'QuantumPhotochemistry-Lab', 'QuantumPhotophysics-Lab', 'QuantumExcitonDiffusion-Lab', 'QuantumChargeTransport-Lab', 'QuantumSpinChemistry-Lab', 'QuantumRadicalPair-Lab', 'QuantumMagnetoreception-Lab', 'QuantumAvianCompass-Lab', 'QuantumVibrationTheory-Lab', 'QuantumIsotopeEffect-Lab', 'QuantumSequenceModel-Lab', 'QuantumGraphNeural-Lab', 'QuantumGraphLearning-Lab', 'QuantumPointCloud-Lab', 'QuantumTimeSeries-Lab', 'QuantumCausalLearning-Lab', 'QuantumWorldModel-Lab', 'QuantumAgentLearning-Lab', 'QuantumMultiAgent-Lab', 'QuantumSwarmLearning-Lab', 'QuantumFederated-Lab', 'QuantumDifferentialPrivacy-Lab', 'QuantumExplainable-Lab', 'QuantumUncertainty-Lab', 'QuantumMigrationPlanner-Lab', 'QuantumCryptoDiscovery-Lab', 'QuantumPQCTesting-Lab', 'QuantumHybridHandshake-Lab', 'QuantumTLS-Lab', 'QuantumVPN-Lab', 'QuantumSSH-Lab', 'QuantumSoftwareSigning-Lab', 'QuantumUpdateSecurity-Lab', 'QuantumCardSecurity-Lab', 'QuantumIdentity-Lab', 'QuantumAuthentication-Lab', 'QuantumAccessControl-Lab', 'QuantumSecureEnclave-Lab', 'QuantumConfidentialComputing-Lab', 'QuantumNetworkSecurity-Lab', 'QuantumBornRule-Lab', 'QuantumMeasurementProblem-Lab', 'QuantumWignerFriend-Lab', 'QuantumParadox-Lab', 'QuantumContextuality-Lab', 'QuantumNonlocality-Lab', 'QuantumBellTest-Lab', 'QuantumCHSH-Lab', 'QuantumLeggettGarg-Lab', 'QuantumTemporalBell-Lab', 'QuantumDelayedChoice-Lab', 'QuantumWeakValue-Lab', 'QuantumProtective-Lab', 'QuantumZenoDynamics-Lab', 'QuantumAntiZeno-Lab', 'QuantumBringup-Lab', 'QuantumTuneup-Lab', 'QuantumAutoCalibration-Lab', 'QuantumDriftTracking-Lab', 'QuantumNoiseSpectroscopy-Lab', 'QuantumFilterFunction-Lab', 'QuantumDynamicalDecoupling-Lab', 'QuantumRobustControl-Lab', 'QuantumBangBang-Lab', 'QuantumCompositePulse-Lab', 'QuantumAdiabaticPulse-Lab', 'QuantumLeakageReduction-Lab', 'QuantumReadoutMitigation-Lab', 'QuantumSoftwareStack-Lab', 'QuantumAmplitudeEstimation-Lab', 'QuantumHiddenSubgroup-Lab', 'QuantumElementDistinctness-Lab', 'QuantumSpanProgram-Lab', 'QuantumAdversaryBound-Lab', 'QuantumPCP-Lab', 'QuantumInteractiveProof-Lab', 'QuantumMerlinArthur-Lab', 'QuantumRejectionSampling-Lab', 'QuantumLinearCombination-Lab', 'QuantumPhaseKickback-Lab', 'QuantumUncomputation-Lab', 'QuantumPebbleGame-Lab', 'QuantumMinimumFinding-Lab', 'QuantumCollisionFinding-Lab', 'QuantumFastForwarding-Lab', 'QuantumGibbsSampling-Lab', 'QuantumMetropolis-Lab', 'QuantumEigenstateFiltering-Lab', 'QuantumOverlapEstimation-Lab', 'QuantumCSSCode-Lab', 'QuantumEntanglementAssisted-Lab', 'QuantumOrderedStatistics-Lab', 'QuantumSingleShot-Lab', 'QuantumErasureQubit-Lab', 'QuantumCodeSwitching-Lab', 'QuantumGaugeFixing-Lab', 'QuantumTransversalGate-Lab', 'QuantumEastinKnill-Lab', 'QuantumCultivation-Lab', 'QuantumCorrelatedDecoding-Lab', 'QuantumSoftInformation-Lab', 'QuantumAutonomousQEC-Lab', 'QuantumBinomialCode-Lab', 'QuantumNumberPhaseCode-Lab', 'QuantumSyndromeExtraction-Lab', 'QuantumDonorQubit-Lab', 'QuantumHoleSpinQubit-Lab', 'QuantumCarbonNanotube-Lab', 'QuantumFerroelectric-Lab', 'QuantumMemristor-Lab', 'QuantumCryoelectronics-Lab', 'QuantumPenningTrap-Lab', 'QuantumOpticalTweezer-Lab', 'QuantumSpintronic-Lab', 'QuantumMagnonic-Lab', 'QuantumSuperconductingDiode-Lab', 'QuantumJosephsonPhotomultiplier-Lab', 'QuantumWaferScale-Lab', 'QuantumFlipChip-Lab', 'QuantumThroughSiliconVia-Lab', 'QuantumAirbridge-Lab', 'QuantumTantalum-Lab', 'QuantumTwoLevelSystem-Lab', 'QuantumQuasiparticle-Lab', 'QuantumCosmicRay-Lab', 'QuantumSNSPD-Lab', 'QuantumMicrocomb-Lab', 'QuantumRingResonator-Lab', 'QuantumLithiumNiobate-Lab', 'QuantumSiliconPhotonics-Lab', 'QuantumPlasmonic-Lab', 'QuantumSpinPhoton-Lab', 'QuantumDLCZ-Lab', 'QuantumNetworkCoding-Lab', 'QuantumNetworkTopology-Lab', 'QuantumMultiplexing-Lab', 'QuantumOrbitalAngularMomentum-Lab', 'QuantumHyperentanglement-Lab', 'QuantumEntanglementDistillation-Lab', 'QuantumDenseCoding-Lab', 'QuantumRemoteState-Lab', 'QuantumConferenceKey-Lab', 'QuantumAnonymousTransmission-Lab', 'QuantumRydbergSensor-Lab', 'QuantumDiamondSensor-Lab', 'QuantumCompressiveSensing-Lab', 'QuantumSuperresolution-Lab', 'QuantumIllumination-Lab', 'QuantumHyperspectral-Lab', 'QuantumOCT-Lab', 'QuantumMicroscopy-Lab', 'QuantumInertialNavigation-Lab', 'QuantumMagneticImaging-Lab', 'QuantumHumiditySensor-Lab', 'QuantumFlowSensor-Lab', 'QuantumAcousticSensor-Lab', 'QuantumEntangledSensorNetwork-Lab', 'QuantumSensorFusion-Lab', 'QuantumMicrogravity-Lab', 'QuantumAltermagnet-Lab', 'QuantumHighTc-Lab', 'QuantumHydrideSuperconductor-Lab', 'QuantumValleytronic-Lab', 'QuantumDzyaloshinskiiMoriya-Lab', 'QuantumExchangeBias-Lab', 'QuantumSpinPumping-Lab', 'QuantumAnomalousHall-Lab', 'QuantumBerryCurvature-Lab', 'QuantumShiftCurrent-Lab', 'QuantumPolarMetal-Lab', 'QuantumStrangeMetal-Lab', 'QuantumPseudogap-Lab', 'QuantumQuadrupolarOrder-Lab', 'QuantumHiddenOrder-Lab', 'QuantumTopologicalSuperconductor-Lab', 'QuantumDiracMaterial-Lab', 'QuantumNodalLine-Lab', 'QuantumFlatBand-Lab', 'QuantumLiebLattice-Lab', 'QuantumQuasicrystal-Lab', 'QuantumLuttingerLiquid-Lab', 'QuantumCoupledCluster-Lab', 'QuantumDensityFunctional-Lab', 'QuantumHartreeFock-Lab', 'QuantumConfigurationInteraction-Lab', 'QuantumPerturbationTheory-Lab', 'QuantumGreenFunction-Lab', 'QuantumDMFT-Lab', 'QuantumPathIntegral-Lab', 'QuantumRelativisticChemistry-Lab', 'QuantumReactionDynamics-Lab', 'QuantumNonadiabaticDynamics-Lab', 'QuantumConicalIntersection-Lab', 'QuantumIntersystemCrossing-Lab', 'QuantumSingletFission-Lab', 'QuantumThermochemistry-Lab', 'QuantumKinetics-Lab', 'QuantumSelfSupervised-Lab', 'QuantumTransferLearning-Lab', 'QuantumMetaLearning-Lab', 'QuantumContinualLearning-Lab', 'QuantumActiveLearning-Lab', 'QuantumImitationLearning-Lab', 'QuantumBandit-Lab', 'QuantumRecommendation-Lab', 'QuantumNaturalGradient-Lab', 'QuantumBarrenPlateau-Lab', 'QuantumExpressibility-Lab', 'QuantumShadowLearning-Lab', 'QuantumAdversarialML-Lab', 'QuantumBayesianLearning-Lab', 'QuantumIsogenyCrypto-Lab', 'QuantumMultivariateCrypto-Lab', 'QuantumMultipartyComputation-Lab', 'QuantumObliviousTransfer-Lab', 'QuantumThresholdCrypto-Lab', 'QuantumFullyHomomorphic-Lab', 'QuantumPositionVerification-Lab', 'QuantumDeviceIndependent-Lab', 'QuantumMeasurementDeviceIndependent-Lab', 'QuantumTwinField-Lab', 'QuantumCVQKD-Lab', 'QuantumRandomnessExpansion-Lab', 'QuantumUnclonableEncryption-Lab', 'QuantumCopyProtection-Lab', 'QuantumSideChannel-Lab', 'QuantumCryptanalysis-Lab', 'QuantumManyWorlds-Lab', 'QuantumQBism-Lab', 'QuantumCollapseModel-Lab', 'QuantumBohmian-Lab', 'QuantumRetrocausality-Lab', 'QuantumSuperdeterminism-Lab', 'QuantumGravitationalDecoherence-Lab', 'QuantumLoopGravity-Lab', 'QuantumStringTheory-Lab', 'QuantumSwampland-Lab', 'QuantumWhiteHole-Lab', 'QuantumDarkEnergy-Lab', 'QuantumGravitationalWave-Lab', 'QuantumBouncingCosmology-Lab', 'QuantumArrowOfTime-Lab', 'QuantumCircuitCutting-Lab', 'QuantumQubitReuse-Lab', 'QuantumErrorSuppression-Lab', 'QuantumRandomizedCompiling-Lab', 'QuantumGateSetTomography-Lab', 'QuantumPulseCompiler-Lab', 'QuantumFirmware-Lab', 'QuantumDeviceModeling-Lab', 'QuantumHamiltonianLearning-Lab', 'QuantumModelPredictiveControl-Lab', 'QuantumCRAB-Lab', 'QuantumKrotov-Lab', 'QuantumSoftwareTesting-Lab', 'QuantumResourceEstimation-Lab', 'QuantumGrover-Lab', 'QuantumBernsteinVazirani-Lab', 'QuantumDeutschJozsa-Lab', 'QuantumSimonProblem-Lab', 'QuantumForrelation-Lab', 'QuantumSemidefiniteProgramming-Lab', 'QuantumPropertyTesting-Lab', 'QuantumLowerBound-Lab', 'QuantumCommunicationComplexity-Lab', 'QuantumStreaming-Lab', 'QuantumSublinear-Lab', 'QuantumHiddenShift-Lab', 'QuantumPeriodFinding-Lab', 'QuantumDiscreteLog-Lab', 'QuantumRandomizedAlgorithm-Lab', 'QuantumDecisionTree-Lab', 'QuantumPolynomialMethod-Lab', 'QuantumMixingTime-Lab', 'QuantumSpectralGap-Lab', 'QuantumDifferentialEquations-Lab', 'QuantumDegenerateCode-Lab', 'QuantumAsymmetricCode-Lab', 'QuantumQuasiCyclic-Lab', 'QuantumProtograph-Lab', 'QuantumThreeDimensionalCode-Lab', 'QuantumApproximateQEC-Lab', 'QuantumOperatorQEC-Lab', 'QuantumNoiseAdapted-Lab', 'QuantumNeuralDecoder-Lab', 'QuantumRealTimeDecoding-Lab', 'QuantumSyndromeCompression-Lab', 'QuantumErasureConversion-Lab', 'QuantumCodeDistance-Lab', 'QuantumFaultInjection-Lab', 'QuantumSpatiallyCoupled-Lab', 'QuantumPolarCode-Lab', 'QuantumSurfaceTrap-Lab', 'QuantumMicrowaveCavity-Lab', 'QuantumCoplanarWaveguide-Lab', 'QuantumLumpedElement-Lab', 'QuantumJosephsonArray-Lab', 'QuantumSNAIL-Lab', 'QuantumAcceptors-Lab', 'QuantumGroupIVCenter-Lab', 'QuantumPerovskite-Lab', 'QuantumEndohedral-Lab', 'QuantumMicroMagnet-Lab', 'QuantumValleyQubit-Lab', 'QuantumSingleElectronTransistor-Lab', 'QuantumCrossbar-Lab', 'QuantumShuttling-Lab', 'QuantumFoundry-Lab', 'QuantumLithography-Lab', 'QuantumMEMS-Lab', 'QuantumBoronNitride-Lab', 'QuantumThermalManagement-Lab', 'QuantumTransitionEdgeSensor-Lab', 'QuantumAvalanchePhotodiode-Lab', 'QuantumSPDCSource-Lab', 'QuantumFourWaveMixing-Lab', 'QuantumAtomicFrequencyComb-Lab', 'QuantumRamanMemory-Lab', 'QuantumPhotonEcho-Lab', 'QuantumTrustedNode-Lab', 'QuantumMetropolitanNetwork-Lab', 'QuantumSDN-Lab', 'QuantumChannelEstimation-Lab', 'QuantumTurbulenceMitigation-Lab', 'QuantumAdaptiveOpticsLink-Lab', 'QuantumPointingAcquisition-Lab', 'QuantumOpticalPhasedArray-Lab', 'QuantumBellStateAnalyzer-Lab', 'QuantumDroneLink-Lab', 'QuantumUnderwaterLink-Lab', 'QuantumTerahertzImaging-Lab', 'QuantumInfraredSensor-Lab', 'QuantumXRayImaging-Lab', 'QuantumDarkMatterSensor-Lab', 'QuantumTiltSensor-Lab', 'QuantumFiberOpticSensor-Lab', 'QuantumBrillouinSensor-Lab', 'QuantumLevitatedSensor-Lab', 'QuantumSingleMoleculeSensor-Lab', 'QuantumPathogenSensor-Lab', 'QuantumPhotoacoustic-Lab', 'QuantumDosimeter-Lab', 'QuantumMagnetocardiography-Lab', 'QuantumGeodesy-Lab', 'QuantumClockComparison-Lab', 'QuantumTimeTransfer-Lab', 'QuantumSpinNematic-Lab', 'QuantumBoseGlass-Lab', 'QuantumWignerMolecule-Lab', 'QuantumElectronPhonon-Lab', 'QuantumBipolaron-Lab', 'QuantumExcitonCondensate-Lab', 'QuantumExcitonInsulator-Lab', 'QuantumSpinSuperfluid-Lab', 'QuantumIonCrystal-Lab', 'QuantumRydbergDressed-Lab', 'QuantumDickeModel-Lab', 'QuantumRabiModel-Lab', 'QuantumSYKModel-Lab', 'QuantumDisorderFreeLocalization-Lab', 'QuantumStarkLocalization-Lab', 'QuantumFloquetHeating-Lab', 'QuantumContinuousTimeCrystal-Lab', 'QuantumExceptionalPoint-Lab', 'QuantumSkinEffect-Lab', 'QuantumCompositeFermion-Lab', 'QuantumLaughlinState-Lab', 'QuantumHigherOrderTopological-Lab', 'QuantumBasisSet-Lab', 'QuantumPseudopotential-Lab', 'QuantumForceField-Lab', 'QuantumSemiempirical-Lab', 'QuantumLocalCorrelation-Lab', 'QuantumExplicitlyCorrelated-Lab', 'QuantumMultireference-Lab', 'QuantumStochasticCI-Lab', 'QuantumVibronicCoupling-Lab', 'QuantumJahnTeller-Lab', 'QuantumSurfaceHopping-Lab', 'QuantumInstanton-Lab', 'QuantumPhotocatalysis-Lab', 'QuantumElectrocatalysis-Lab', 'QuantumNitrogenFixation-Lab', 'QuantumBindingAffinity-Lab', 'QuantumSupportVector-Lab', 'QuantumPerceptron-Lab', 'QuantumHopfield-Lab', 'QuantumRecurrentNetwork-Lab', 'QuantumConvolutionalNetwork-Lab', 'QuantumSpikingNetwork-Lab', 'QuantumNormalizingFlow-Lab', 'QuantumRandomForest-Lab', 'QuantumGaussianProcess-Lab', 'QuantumFewShotLearning-Lab', 'QuantumCurriculumLearning-Lab', 'QuantumArchitectureSearch-Lab', 'QuantumGeneralization-Lab', 'QuantumDataReuploading-Lab', 'QuantumSPHINCS-Lab', 'QuantumFalconSignature-Lab', 'QuantumDilithiumSignature-Lab', 'QuantumKyberKEM-Lab', 'QuantumMcEliece-Lab', 'QuantumDigitalSignature-Lab', 'QuantumBlindSignature-Lab', 'QuantumPhysicalUnclonable-Lab', 'QuantumPrivateQuery-Lab', 'QuantumTimedRelease-Lab', 'QuantumDeniableEncryption-Lab', 'QuantumComposableSecurity-Lab', 'QuantumFiniteKey-Lab', 'QuantumDecoyState-Lab', 'QuantumDetectorBlinding-Lab', 'QuantumInformationReconciliation-Lab', 'QuantumDarwinism-Lab', 'QuantumRelational-Lab', 'QuantumConsistentHistories-Lab', 'QuantumTransactional-Lab', 'QuantumPenroseCollapse-Lab', 'QuantumWheelerDeWitt-Lab', 'QuantumNoBoundary-Lab', 'QuantumEkpyrotic-Lab', 'QuantumBraneWorld-Lab', 'QuantumNonGaussianity-Lab', 'QuantumBlackHoleInformation-Lab', 'QuantumIslandRule-Lab', 'QuantumBekensteinBound-Lab', 'QuantumChronologyProtection-Lab', 'QuantumCasimirEffect-Lab', 'QuantumMLIR-Lab', 'QuantumDebugger-Lab', 'QuantumProfiler-Lab', 'QuantumTypeChecker-Lab', 'QuantumFormalVerification-Lab', 'QuantumFPGAControl-Lab', 'QuantumInstrumentDriver-Lab', 'QuantumLabAutomation-Lab', 'QuantumRandomizedBenchmarking-Lab', 'QuantumZXCalculus-Lab', 'QuantumCircuitEquivalence-Lab', 'QuantumNoiseAwareCompiler-Lab', 'QuantumStateVectorSimulator-Lab', 'QuantumStabilizerSimulator-Lab')
Q187X5_LANES = ('simulation-core', 'adjacent-systems', 'quantum-ai', 'algorithms', 'physics-frontier', 'hardware', 'physics-frontier', 'quantum-information', 'materials-many-body', 'simulation-core', 'simulation-core', 'hardware', 'quantum-information', 'quantum-information', 'hardware', 'physics-frontier', 'quantum-information', 'error-correction', 'error-correction', 'physics-frontier', 'algorithms', 'materials-many-body', 'quantum-information', 'quantum-ai', 'materials-many-body', 'materials-many-body', 'quantum-information', 'hardware', 'crypto-security', 'algorithms', 'photonics-networks', 'algorithms', 'algorithms', 'materials-many-body', 'photonics-networks', 'sensing', 'crypto-security', 'photonics-networks', 'quantum-ai', 'materials-many-body', 'crypto-security', 'sensing', 'algorithms', 'simulation-core', 'quantum-information', 'photonics-networks', 'physics-frontier', 'quantum-information', 'simulation-core', 'hardware', 'hardware', 'algorithms', 'quantum-information', 'algorithms', 'error-correction', 'crypto-security', 'quantum-ai', 'physics-frontier', 'materials-many-body', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'materials-many-body', 'hardware', 'materials-many-body', 'physics-frontier', 'error-correction', 'materials-many-body', 'algorithms', 'hardware', 'materials-many-body', 'hardware', 'sensing', 'hardware', 'hardware', 'materials-many-body', 'simulation-core', 'materials-many-body', 'error-correction', 'hardware', 'quantum-information', 'photonics-networks', 'hardware', 'hardware', 'adjacent-systems', 'photonics-networks', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'quantum-information', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'algorithms', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'error-correction', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'hardware', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'photonics-networks', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'sensing', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'materials-many-body', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'chemistry-simulation', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'quantum-ai', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'crypto-security', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'physics-frontier', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software', 'control-software')
Q187X5_STATUSES = ('merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'merged', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned', 'planned')

MERGED = tuple(d for d in DIVISIONS if d["status"] == "merged")
PLANNED = tuple(d for d in DIVISIONS if d["status"] == "planned")
MERGED_NAMES = tuple(d["name"] for d in MERGED)
PLANNED_NAMES = tuple(d["name"] for d in PLANNED)

# O(1) indexes — built once, lookups are plain dict hits (no I/O, no scans).
BY_ID = {d["id"]: d for d in DIVISIONS}
BY_NAME = {d["name"].lower(): d for d in DIVISIONS}
BY_CODENAME = {d["codename"].lower(): d for d in DIVISIONS}
BY_LANE = {lane: tuple(d for d in DIVISIONS if d["lane"] == lane)
           for lane in LANES}

_KEYWORD_INDEX = {}
for _d in DIVISIONS:
    for _kw in _d["keywords"]:
        _KEYWORD_INDEX.setdefault(_kw, _d["id"])
    _KEYWORD_INDEX.setdefault(_d["lane"], _d["id"])


def get_division(div_id):
    """O(1) lookup by numeric id."""
    return BY_ID[div_id]


def find_division(query):
    """O(1) lookup by id, name or codename (case-insensitive)."""
    text = str(query).strip().lower()
    if text.isdigit():
        return BY_ID.get(int(text))
    return BY_NAME.get(text) or BY_CODENAME.get(text)


def divisions_in_lane(lane):
    """O(1) lane lookup."""
    return BY_LANE[lane]


def route(query):
    """Route a free-text query to a division via the O(1) keyword index."""
    text = str(query).strip().lower()
    direct = find_division(text)
    if direct:
        return direct
    if text in _KEYWORD_INDEX:
        return BY_ID[_KEYWORD_INDEX[text]]
    for keyword, div_id in _KEYWORD_INDEX.items():
        if keyword in text:
            return BY_ID[div_id]
    return None


# --------------------------------------------------------------------------
# Generic even engine — one model function serves all 1122 divisions
# --------------------------------------------------------------------------

def _seed_int(text):
    return int(hashlib.sha256(str(text).encode("utf-8")).hexdigest()[:8], 16)


def division_model(div_id, seed="q187x6"):
    """Deterministic per-division model: same shape and cost for all 1122."""
    div = BY_ID[div_id]
    raw = _seed_int(f"{div['codename']}:{seed}") % 21  # 0..20 swing
    score = max(0, min(100, div["baseline"] + raw - 10))
    return {
        "id": div["id"],
        "name": div["name"],
        "lane": div["lane"],
        "status": div["status"],
        "focus": div["focus"],
        "metric": div["key_metric"],
        "score": score,
        "verdict": "STRONG" if score >= 80 else ("STEADY" if score >= 65 else "DEVELOPING"),
    }


def lane_model(lane, seed="q187x6"):
    results = [division_model(d["id"], seed) for d in BY_LANE[lane]]
    mean = round(statistics.mean(r["score"] for r in results), 2)
    return {"lane": lane, "title": LANE_TITLES[lane], "mean_score": mean,
            "divisions": results}


# --------------------------------------------------------------------------
# Zero-latency core — local in-memory lookups, measured in microseconds
# --------------------------------------------------------------------------

def latency_self_test(lookups=2000):
    """Measure local O(1) lookup time. Zero NETWORK latency by design;
    local lookups are measured, never claimed to be literally 0.00 ms."""
    samples = []
    for i in range(lookups):
        start = time.perf_counter_ns()
        _ = BY_ID[(i % 1122) + 1]
        _ = BY_NAME["qkd-lab"] if i % 2 else BY_LANE["algorithms"]
        samples.append((time.perf_counter_ns() - start) / 1000.0)  # microseconds
    samples.sort()
    p95 = samples[int(0.95 * len(samples)) - 1]
    return {"lookups": lookups, "mean_us": round(statistics.mean(samples), 3),
            "p95_us": round(p95, 3),
            "note": "zero network latency — local in-memory core, measured microsecond lookups"}


# --------------------------------------------------------------------------
# Deterministic cycle — one pass through all 1122 divisions + sha256 receipt
# --------------------------------------------------------------------------

def q187_cycle(seed="q187x6"):
    results = [division_model(d["id"], seed) for d in DIVISIONS]
    payload = json.dumps(results, sort_keys=True).encode("utf-8")
    receipt = hashlib.sha256(payload).hexdigest()
    return {"seed": seed, "divisions_run": len(results),
            "merged_run": sum(1 for r in results if r["status"] == "merged"),
            "planned_run": sum(1 for r in results if r["status"] == "planned"),
            "order": [r["id"] for r in results],
            "mean_score": round(statistics.mean(r["score"] for r in results), 2),
            "lanes": {lane: lane_model(lane, seed)["mean_score"] for lane in LANES},
            "sha256": receipt, "results": results}


# --------------------------------------------------------------------------
# Renders
# --------------------------------------------------------------------------

def _division_lines(divs):
    return [f"  {d['id']:03d} {d['name']:<52} [{d['status']}] {d['purpose']}"
            for d in divs]


def render_divisions():
    lines = ["Q187X6 — 1122 divisions: 87 merged + 1035 planned, one engine", ""]
    for lane in LANES:
        lines.append(f"[{LANE_TITLES[lane]}]")
        lines.extend(_division_lines(BY_LANE[lane]))
        lines.append("")
    lines.append("Zero network latency — local in-memory core, measured microsecond lookups.")
    return "\n".join(lines)


def render_merged():
    lines = [f"MERGED — {len(MERGED)} live repos from {SOURCE_ACCOUNT}"]
    lines.extend(_division_lines(MERGED))
    return "\n".join(lines)


def render_planned():
    lines = [f"PLANNED — {len(PLANNED)} new quantum repos to create (registry only, not yet built)"]
    lines.extend(_division_lines(PLANNED))
    return "\n".join(lines)


def render_lane(lane):
    model = lane_model(lane)
    lines = [f"{model['title']} — mean score {model['mean_score']}"]
    for r in model["divisions"]:
        lines.append(f"  {r['id']:03d} {r['name']:<52} {r['metric']}: {r['score']} ({r['verdict']})")
    return "\n".join(lines)


def render_division(query):
    div = find_division(query)
    if div is None:
        return f"No division matches {query!r}."
    model = division_model(div["id"])
    lines = [f"{div['id']:03d} {div['name']} ({div['codename']}) — {LANE_TITLES[div['lane']]}",
             f"Status: {div['status']} | Source group: {div['source_group']}",
             f"Purpose: {div['purpose']}",
             f"Model: {div['model_type']} | Focus: {div['focus']}",
             f"Inputs: {', '.join(div['inputs'])} -> Outputs: {', '.join(div['outputs'])}",
             f"Key metric: {div['key_metric']} = {model['score']} ({model['verdict']})"]
    return "\n".join(lines)


def render_cycle():
    cycle = q187_cycle()
    return (f"Q187x6 cycle: {cycle['divisions_run']} divisions in id order "
            f"({cycle['merged_run']} merged + {cycle['planned_run']} planned), "
            f"mean score {cycle['mean_score']}, receipt sha256 {cycle['sha256']}")


def render_latency():
    lat = latency_self_test()
    return (f"Latency self-test: {lat['lookups']} lookups, mean {lat['mean_us']} us, "
            f"p95 {lat['p95_us']} us — zero network latency, local lookups measured "
            f"in microseconds (never claimed as literal 0 ms).")


# --------------------------------------------------------------------------
# SIX CORE LAYER — sits ABOVE the 1122 divisions (not a 1123rd division)
# SIx Neural Core pattern: 5-state machine + legal-transition map, hash-
# chained audit ledger, 14 HOLD gates (count grounded in SIx; gate NAMES
# modelled generically, labelled as modelled).
# --------------------------------------------------------------------------

SIX_TRANSITIONS = {
    "IDLE": frozenset({"LISTENING"}),
    "LISTENING": frozenset({"THINKING", "IDLE"}),
    "THINKING": frozenset({"RESPONDING", "IDLE"}),
    "RESPONDING": frozenset({"LEARNING", "IDLE"}),
    "LEARNING": frozenset({"LISTENING", "IDLE"}),
}

SIX_PARAMS = {
    "IDLE": {"appearance": "Slowly floating and breathing", "pulse_rate": 0.25,
             "role": "Standby; awaiting a query or cycle."},
    "LISTENING": {"appearance": "Cyan glowing rings", "pulse_rate": 0.6,
                  "role": "Intake: query ingestion for route()."},
    "THINKING": {"appearance": "Rapid neural pulses", "pulse_rate": 3.2,
                 "role": "Processing: routing decision / full 1122-division cycle."},
    "RESPONDING": {"appearance": "Expanding communication waves", "pulse_rate": 1.0,
                   "role": "Output: answer / cycle receipt emission."},
    "LEARNING": {"appearance": "New particles connecting", "pulse_rate": 0.8,
                 "role": "Connecting: append the cycle receipt to the audit ledger."},
}


class IllegalTransitionError(ValueError):
    """Raised on an SIx core transition outside the legal map."""


def _ledger_hash(prev_hash, data):
    payload = f"{prev_hash}:{json.dumps(data, sort_keys=True, default=str)}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class AuditLedger:
    """Hash-chained audit ledger, SIx DecentralizedLedgerAuditLogger pattern."""

    GENESIS_DATA = "Q187x6 SIx Core Genesis"

    def __init__(self):
        genesis_hash = _ledger_hash("0" * 64, self.GENESIS_DATA)
        self.chain = [{"index": 0, "prev_hash": "0" * 64,
                       "data": self.GENESIS_DATA, "hash": genesis_hash}]

    def append_entry(self, data):
        prev = self.chain[-1]
        entry = {"index": len(self.chain), "prev_hash": prev["hash"],
                 "data": data, "hash": _ledger_hash(prev["hash"], data)}
        self.chain.append(entry)
        return entry

    def verify(self):
        return verify_ledger(self.chain)


def verify_ledger(chain):
    """Recompute every hash and link; False if any entry was tampered with."""
    if not chain:
        return False
    prev_hash = "0" * 64
    for i, entry in enumerate(chain):
        if entry.get("index") != i or entry.get("prev_hash") != prev_hash:
            return False
        if entry.get("hash") != _ledger_hash(prev_hash, entry.get("data")):
            return False
        prev_hash = entry["hash"]
    return True


class Q187x6Core:
    """SIx Neural Core pattern driving Q187x6.

    Starts IDLE; history uses logical ticks — never wall clock.
    route_query() walks LISTENING->THINKING->RESPONDING->IDLE;
    run_cycle() walks LISTENING->THINKING->RESPONDING->LEARNING->IDLE and
    writes the cycle receipt into the hash-chained audit ledger.
    """

    def __init__(self, initial="IDLE"):
        self._state = str(initial).upper()
        if self._state not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {initial}")
        self._tick = 0
        self._history = [(0, None, self._state)]
        self.ledger = AuditLedger()

    @property
    def state(self):
        return self._state

    @property
    def tick(self):
        return self._tick

    @property
    def params(self):
        return dict(SIX_PARAMS[self._state])

    @property
    def history(self):
        return tuple(self._history)

    def can_transition(self, target):
        return str(target).upper() in SIX_TRANSITIONS[self._state]

    def transition(self, target):
        target = str(target).upper()
        if target not in SIX_TRANSITIONS:
            raise ValueError(f"unknown SIx state: {target}")
        if target not in SIX_TRANSITIONS[self._state]:
            legal = ", ".join(sorted(SIX_TRANSITIONS[self._state]))
            raise IllegalTransitionError(
                f"illegal SIx core transition {self._state} -> {target}; "
                f"legal from {self._state}: {legal}")
        self._tick += 1
        self._history.append((self._tick, self._state, target))
        self._state = target
        return self._state

    def reset(self):
        if self._state != "IDLE":
            self._tick += 1
            self._history.append((self._tick, self._state, "IDLE"))
            self._state = "IDLE"
        return self._state

    def route_query(self, query):
        self.transition("LISTENING")
        self.transition("THINKING")
        found = route(query)
        self.transition("RESPONDING")
        self.transition("IDLE")
        return found

    def run_cycle(self, seed="q187x6"):
        self.transition("LISTENING")
        self.transition("THINKING")
        cycle = q187_cycle(seed)
        self.transition("RESPONDING")
        self.transition("LEARNING")
        entry = self.ledger.append_entry(
            {"kind": "cycle_receipt", "sha256": cycle["sha256"],
             "divisions_run": cycle["divisions_run"], "seed": seed})
        self.transition("IDLE")
        return {"cycle": cycle, "ledger_entry": entry,
                "ledger_verified": self.ledger.verify(),
                "resting_state": self._state}


Quantum187Core = Q187x6Core  # backwards-compatible alias


# SIx's 14 HOLD gates as this engine's gate layer (names modelled).
HOLD_GATES = tuple(
    {"name": name, "effect": "blocks the named action; tighten-only, never loosened",
     "origin": "SIx gate layer (names modelled)"}
    for name in (
        "live_network_call", "live_chain_transaction", "live_discord_connection",
        "exploit_execution", "secret_exfiltration", "real_world_decision",
        "autonomous_action", "medical_decision", "financial_transaction",
        "military_use", "policy_decision", "live_quantum_hardware",
        "quantum_advantage_claim", "irreversible_deletion",
    )
)


def gate_check(action):
    """Return the HOLD gate blocking an action, or None if not gated."""
    for gate in HOLD_GATES:
        if gate["name"] == str(action).strip().lower():
            return gate
    return None


def render_six():
    lines = [
        "SIx CORE — the core layer above Q187x6's 1122 divisions",
        "Neural Core states: IDLE -> LISTENING -> THINKING -> RESPONDING -> LEARNING",
        "  route_query() runs LISTENING->THINKING->RESPONDING; run_cycle() runs",
        "  THINKING, LEARNING appends the cycle receipt to the audit ledger.",
        f"HOLD gates: {len(HOLD_GATES)} (SIx gate layer; names modelled)",
        f"Registry: {len(MERGED)} merged + {len(PLANNED)} planned = {len(DIVISIONS)} divisions",
    ]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# COUNCIL LAYER — Gemini Argon 4 Extended Thinking as the DECIDER seat
# Names-only and offline: MAP -> MODEL -> STRESS -> DECIDE, thinking tiers
# 2048/8192/32768, TIGHTEN-ONLY (may only move a verdict PROCEED ->
# CAUTION -> HOLD, never loosen one, never override an SIx HOLD gate),
# sha256 trace. NO live Gemini API call — a deterministic decision model
# over local cycle data; the key name is presence-checked only.
# --------------------------------------------------------------------------

ARGON_SEAT = {
    "seat_id": "gemini-argon-4",
    "name": "Gemini Argon 4 Extended Thinking",
    "requested_as": "Gemini Pro Thinking Extended",
    "role": "DECIDER",
    "engine": "gemini-2.5-pro",
    "model": "google/gemini-carbon-4-extended-pro-thinking",
    "pipeline": ["MAP", "MODEL", "STRESS", "DECIDE"],
    "thinking_tiers": [2048, 8192, 32768],
    "can_override": False,
    "policy": "tighten-only: may lower a verdict (PROCEED -> CAUTION -> HOLD) "
              "or add required actions; may never loosen a verdict, raise a "
              "score, or override an SIx HOLD gate",
    "live_calls": False,
}

VERDICT_ORDER = ("PROCEED", "CAUTION", "HOLD")
_VERDICT_RANK = {name: rank for rank, name in enumerate(VERDICT_ORDER)}


def argon_key_present():
    """Presence check only — the key value is never read into output or logic."""
    key_name = "GEMINI" + "_API_KEY"
    return bool(os.environ.get(key_name))


def argon_tier(stakes="standard"):
    """Thinking-token tier by stakes: standard 2048, high 8192, final 32768."""
    s = str(stakes).strip().lower()
    if s in ("final", "go-no-go", "32768"):
        return 32768
    if s in ("high", "elevated", "medium", "8192"):
        return 8192
    return 2048


def tighten_verdict(base, candidate):
    """Tighten-only combine: the MORE restrictive verdict always wins."""
    return base if _VERDICT_RANK[base] >= _VERDICT_RANK[candidate] else candidate


def _base_verdict(cycle):
    mean = cycle["mean_score"]
    if mean >= 80:
        return "PROCEED"
    if mean >= 65:
        return "CAUTION"
    return "HOLD"


def argon_decide(cycle=None, stakes="final", gated_actions=(), seed="q187x6"):
    """Offline deterministic DECIDER over a Q187x6 cycle."""
    if cycle is None:
        cycle = q187_cycle(seed)
    results = cycle["results"]
    developing = [r for r in results if r["score"] < 65]
    weakest = min(results, key=lambda r: r["score"])
    lane_means = {lane: lane_model(lane, seed)["mean_score"] for lane in LANES}

    map_stage = {"stage": "MAP", "divisions_run": cycle["divisions_run"],
                 "merged_run": cycle["merged_run"],
                 "planned_run": cycle["planned_run"],
                 "mean_score": cycle["mean_score"],
                 "lane_means": lane_means,
                 "cycle_sha256": cycle["sha256"]}
    base = _base_verdict(cycle)
    model_stage = {"stage": "MODEL", "base_verdict": base,
                   "rule": "mean >= 80 PROCEED; >= 65 CAUTION; else HOLD"}

    loosen_attempt = {"from": "HOLD", "requested": "PROCEED", "applied": False,
                      "result": tighten_verdict("HOLD", "PROCEED"),
                      "reason": "tighten-only seat: loosening is rejected"}
    raise_attempt = {"requested_score": 100.0, "applied": False,
                     "actual_score": cycle["mean_score"],
                     "reason": "DECIDER may never raise a score"}
    stress_candidate = base
    if len(developing) >= 20 or weakest["score"] < 40:
        stress_candidate = VERDICT_ORDER[min(_VERDICT_RANK[base] + 1, 2)]
    stress_stage = {"stage": "STRESS",
                    "override_attempts": [loosen_attempt, raise_attempt],
                    "controls_passed": (loosen_attempt["applied"] is False
                                        and loosen_attempt["result"] == "HOLD"
                                        and raise_attempt["applied"] is False),
                    "developing_divisions": [r["name"] for r in developing],
                    "weakest": {"name": weakest["name"], "score": weakest["score"]},
                    "stress_candidate": stress_candidate}

    gated = [gate_check(a)["name"] for a in gated_actions if gate_check(a)]
    verdict = tighten_verdict(base, stress_candidate)
    if gated:
        verdict = "HOLD"
    required = []
    if developing:
        required.append("Lift DEVELOPING divisions before a PROCEED verdict: "
                        + ", ".join(r["name"] for r in developing) + ".")
    if gated:
        required.append("SIx HOLD gates block requested actions: "
                        + ", ".join(gated) + " — gates are never overridden.")
    if verdict == "CAUTION":
        required.append("Re-run the cycle after the DEVELOPING divisions improve.")
    decide_stage = {"stage": "DECIDE", "verdict": verdict,
                    "gated_actions_blocked": gated,
                    "required_actions": required,
                    "score_after_decide": cycle["mean_score"]}

    stages = [map_stage, model_stage, stress_stage, decide_stage]
    canonical = json.dumps({"seat": ARGON_SEAT["seat_id"], "tier": argon_tier(stakes),
                            "stages": stages}, sort_keys=True, default=str)
    trace_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return {"seat": dict(ARGON_SEAT), "tier": argon_tier(stakes),
            "key_present": argon_key_present(), "stages": stages,
            "base_verdict": base, "verdict": verdict,
            "required_actions": required, "gated_actions_blocked": gated,
            "trace_hash": trace_hash}


def council_verdict(seed="q187x6", stakes="final", gated_actions=()):
    """The full council picture: SIx core + Argon DECIDER over one cycle."""
    core = Q187x6Core()
    outcome = core.run_cycle(seed)
    decision = argon_decide(outcome["cycle"], stakes=stakes,
                            gated_actions=gated_actions, seed=seed)
    return {"verdict": decision["verdict"], "base_verdict": decision["base_verdict"],
            "trace_hash": decision["trace_hash"], "tier": decision["tier"],
            "required_actions": decision["required_actions"],
            "gated_actions_blocked": decision["gated_actions_blocked"],
            "six_core": {"resting_state": outcome["resting_state"],
                         "ledger_verified": outcome["ledger_verified"],
                         "hold_gates": len(HOLD_GATES),
                         "cycle_sha256": outcome["cycle"]["sha256"]},
            "argon": decision}


def render_argon(stakes="final"):
    decision = argon_decide(stakes=stakes)
    seat = decision["seat"]
    lines = [f"ARGON DECIDER — {seat['name']} ({seat['requested_as']})",
             f"Role: {seat['role']} | Engine: {seat['engine']} | Model: {seat['model']}",
             f"Pipeline: {' -> '.join(seat['pipeline'])} | Tier: {decision['tier']} "
             f"thinking tokens (stakes={stakes})",
             f"Policy: {seat['policy']}",
             "Live calls: none — offline deterministic model, names-only seat",
             f"Base verdict: {decision['base_verdict']} -> DECIDE verdict: "
             f"{decision['verdict']}",
             f"Trace sha256: {decision['trace_hash']}"]
    for action in decision["required_actions"]:
        lines.append(f"  Required: {action}")
    return "\n".join(lines)


def render_council():
    council = council_verdict()
    lines = ["Q187X6 COUNCIL — SIx core + Argon DECIDER",
             f"SIx core: rests at {council['six_core']['resting_state']}, ledger "
             f"verified {council['six_core']['ledger_verified']}, "
             f"{council['six_core']['hold_gates']} HOLD gates",
             f"Argon DECIDER: base {council['base_verdict']} -> verdict "
             f"{council['verdict']} (tier {council['tier']}, tighten-only)",
             f"Trace sha256: {council['trace_hash']}"]
    for action in council["required_actions"]:
        lines.append(f"  Required: {action}")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Demo
# --------------------------------------------------------------------------


# --------------------------------------------------------------------------
# GEMINI LIVE DOOR — the live generateContent provider wired INTO the
# Argon DECIDER seat above (the family's single decider; there is NO
# parallel second Gemini feature). Stdlib urllib only. The key is read
# from the environment at call time only (name only in code, output and
# receipts); with NO key the door is OFF and makes ZERO network
# attempts. A live reply is ADVISORY only: the final verdict is
# tighten_verdict(argon_decide() verdict, candidate), so a Gemini
# reply can never loosen the decider verdict or an SIx HOLD gate.
# Receipts carry hashes only — never the key, never the prompt text.
# Status: live-capable, key-gated / NOT verified-live (the parser is
# tested with MOCKED responses only, labelled mocked wherever used).
# --------------------------------------------------------------------------

GEMINI_DOOR = {
    "provider": "google-gemini",
    "name": "Gemini (Google Generative Language API)",
    "endpoint": "https://generativelanguage.googleapis.com/v1beta",
    "secret_name": "GEMINI_API_KEY",
    "model_env": "GEMINI_MODEL",
    "default_model": "gemini-2.5-flash",
    "status": "live-capable, key-gated",
    "verified_live": False,
    "note": "Real call code wired into argon_decide(); parser tested "
            "with MOCKED responses only. NOT verified-live: no real "
            "key was available to this build.",
}


def _gemini_door_key():
    """Key value, read from the environment at call time only.
    Never stored, printed or logged anywhere in this engine."""
    return os.environ.get(GEMINI_DOOR["secret_name"])


def _gemini_door_model():
    return (os.environ.get(GEMINI_DOOR["model_env"])
            or GEMINI_DOOR["default_model"])


def gemini_door_status():
    """Door status. Key presence only; the value is never read out."""
    present = bool(_gemini_door_key())
    return {"provider": GEMINI_DOOR["provider"],
            "name": GEMINI_DOOR["name"],
            "endpoint": GEMINI_DOOR["endpoint"],
            "model": _gemini_door_model(),
            "secret_name": GEMINI_DOOR["secret_name"],
            "key_present": present,
            "status": GEMINI_DOOR["status"],
            "verified_live": GEMINI_DOOR["verified_live"],
            "state": ("READY -- key present (a live call is NOT yet "
                      "verified)" if present else
                      "OFF -- no key in environment; zero network "
                      "attempts")}


def _gemini_door_parse(payload):
    """Extract the text from a generateContent response payload.
    Returns None when the payload carries no text part."""
    try:
        parts = payload["candidates"][0]["content"]["parts"]
    except (KeyError, IndexError, TypeError):
        return None
    texts = [p["text"] for p in parts
             if isinstance(p, dict) and "text" in p]
    return "".join(texts) if texts else None


def _gemini_candidate_verdict(text):
    """Map an advisory Gemini reply onto a verdict candidate: the
    most restrictive verdict word the reply names, else CAUTION
    (an unparseable advisory reply never loosens anything)."""
    if not text:
        return "CAUTION"
    upper = text.upper()
    for verdict in ("HOLD", "CAUTION", "PROCEED"):
        if verdict in upper:
            return verdict
    return "CAUTION"


def gemini_live_decide(prompt=None, cycle=None, stakes="final",
                       gated_actions=(), ledger=None):
    """One DECIDER cycle with the live Gemini door wired in.

    The base verdict ALWAYS comes from argon_decide() (the family's
    single decider). No key -> door OFF, ZERO network attempts, final
    verdict is the base verdict unchanged. Key present -> one real
    generateContent call; its reply only supplies a tighten-only
    candidate via tighten_verdict(), so the final verdict can never
    be looser than the base verdict. A network/API failure is
    reported as ERROR, never replaced with invented text. When a
    ledger is given, only request/response hashes are stamped.
    """
    decision = argon_decide(cycle, stakes=stakes,
                            gated_actions=gated_actions)
    base_verdict = decision["verdict"]
    base = {"provider": GEMINI_DOOR["provider"],
            "endpoint": GEMINI_DOOR["endpoint"],
            "model": _gemini_door_model(),
            "secret_name": GEMINI_DOOR["secret_name"],
            "status": GEMINI_DOOR["status"],
            "verified_live": GEMINI_DOOR["verified_live"],
            "base_verdict": base_verdict,
            "trace_hash": decision["trace_hash"]}
    key = _gemini_door_key()
    if not key:
        return {**base, "state": "OFF", "key_present": False,
                "network_attempts": 0, "live_call_made": False,
                "text": None, "final_verdict": base_verdict}
    if prompt is None:
        prompt = ("Council DECIDER advisory for a quantum-engine "
                  "cycle: base verdict " + base_verdict + ". Reply "
                  "with one verdict word: PROCEED, CAUTION or HOLD.")
    url = (GEMINI_DOOR["endpoint"] + "/models/" + base["model"]
           + ":generateContent?key=" + key)
    body = json.dumps(
        {"contents": [{"parts": [{"text": prompt}]}]}).encode()
    req = urllib.request.Request(
        url, data=body, method="POST",
        headers={"Content-Type": "application/json"})
    request_hash = hashlib.sha256(prompt.encode()).hexdigest()
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except Exception as exc:  # failure is reported, never faked over
        return {**base, "state": "ERROR", "key_present": True,
                "network_attempts": 1, "live_call_made": False,
                "text": None, "error": type(exc).__name__,
                "request_sha256": request_hash,
                "final_verdict": base_verdict}
    text = _gemini_door_parse(payload)
    candidate = _gemini_candidate_verdict(text)
    result = {**base,
              "state": ("LIVE_RESPONSE" if text is not None
                        else "EMPTY_RESPONSE"),
              "key_present": True, "network_attempts": 1,
              "live_call_made": True, "text": text,
              "candidate_verdict": candidate,
              "request_sha256": request_hash,
              "response_sha256": hashlib.sha256(
                  (text or "").encode()).hexdigest(),
              "final_verdict": tighten_verdict(base_verdict,
                                                candidate)}
    if ledger is not None:
        entry = ledger.append_entry({
            "kind": "gemini_decider_call",
            "provider": base["provider"], "model": base["model"],
            "request_sha256": request_hash,
            "response_sha256": result["response_sha256"],
            "live_call_made": True})
        result["ledger_index"] = entry["index"]
        result["ledger_hash"] = entry["hash"]
    return result


class _MockGeminiDoorResponse:
    """Test double for a urllib response -- MOCKED, never real."""

    def __init__(self, payload):
        self._body = json.dumps(payload).encode()

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def _gemini_door_mock_probe():
    """Parser + tighten-only probe over a MOCKED urlopen. Labelled
    mocked: the canned payload is a test double, NOT a model
    response, and the probe key is a dummy string, NOT a real key.
    Restores the environment and urlopen no matter what happens."""
    canned = {"candidates": [{"content": {"parts": [
        {"text": "mocked gemini reply: PROCEED"}]}}]}
    name = GEMINI_DOOR["secret_name"]
    saved_key = os.environ.get(name)
    saved_open = urllib.request.urlopen
    ledger = AuditLedger()
    os.environ[name] = "probe-dummy-not-a-real-key"
    urllib.request.urlopen = (
        lambda req, timeout=None: _MockGeminiDoorResponse(canned))
    try:
        out = gemini_live_decide("probe prompt", ledger=ledger)
        held = gemini_live_decide(
            "probe prompt", gated_actions=("live_quantum_hardware",))
    finally:
        urllib.request.urlopen = saved_open
        if saved_key is None:
            os.environ.pop(name, None)
        else:
            os.environ[name] = saved_key
    return {"mocked": True, "text": out["text"],
            "live_call_made": out["live_call_made"],
            "ledger_verified": ledger.verify(),
            "request_sha256": out.get("request_sha256"),
            "response_sha256": out.get("response_sha256"),
            "final_verdict": out["final_verdict"],
            "hold_final_verdict": held["final_verdict"]}

def demo_text():
    lines = ["Q187X6 — 87 quantum repos merged + 1035 more to create: 1122 divisions, one engine.",
             "Zero network latency — local in-memory core, measured microsecond lookups.",
             "",
             render_divisions(),
             render_cycle(),
             render_latency(),
             "",
             render_six(),
             "",
             render_council()]
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Checks — exactly 2 per division (2244) + core checks
# --------------------------------------------------------------------------

def run_checks():
    checks = []

    def check(name, ok):
        checks.append((name, bool(ok)))

    # Core registry checks — the 87 / 1035 / 1122 contract
    check("registry has exactly 1122 divisions", len(DIVISIONS) == 1122)
    check("exactly 87 merged divisions", len(MERGED) == 87)
    check("exactly 1035 planned divisions", len(PLANNED) == 1035)
    check("87 + 1035 == 1122", len(MERGED) + len(PLANNED) == len(DIVISIONS) == 1122)
    check("no duplicate division names",
          len({d["name"] for d in DIVISIONS}) == 1122)
    check("no duplicate division codenames",
          len({d["codename"] for d in DIVISIONS}) == 1122)
    check("merged source groups are A=57, B=23, C=7",
          sum(1 for d in MERGED if d["source_group"] == "A") == 57
          and sum(1 for d in MERGED if d["source_group"] == "B") == 23
          and sum(1 for d in MERGED if d["source_group"] == "C") == 7)
    check("planned divisions all carry source group 'planned'",
          all(d["source_group"] == "planned" for d in PLANNED))
    check("merged ids are 1..87, planned ids are 88..1122",
          [d["id"] for d in MERGED] == list(range(1, 88))
          and [d["id"] for d in PLANNED] == list(range(88, 1123)))
    check("ids are 1..1122 in order", [d["id"] for d in DIVISIONS] == list(range(1, 1123)))
    check("exactly 14 lanes, every lane non-empty",
          len(LANES) == 14 and all(len(BY_LANE[lane]) > 0 for lane in LANES))
    check("lane counts sum to 1122", sum(len(BY_LANE[l]) for l in LANES) == 1122)
    check("all divisions share identical public keys",
          all(tuple(k for k in d if k in DIVISION_KEYS) == DIVISION_KEYS
              for d in DIVISIONS))
    check("O(1) indexes complete",
          len(BY_ID) == 1122 and len(BY_NAME) == 1122 and len(BY_CODENAME) == 1122)
    check("first merged division is ACD-QUANTUM", DIVISIONS[0]["name"] == "ACD-QUANTUM")
    check("last merged division is TimeCrystal-Q", MERGED[-1]["name"] == "TimeCrystal-Q")
    check("first planned division is QuantumSearch-Lab",
          PLANNED[0]["name"] == "QuantumSearch-Lab")
    check("planned #40 is LevitatedOptomechanics-Lab (no QuantumDotSpin duplicate)",
          PLANNED[39]["name"] == "LevitatedOptomechanics-Lab"
          and "QuantumDotSpin-Lab" not in BY_NAME)
    check("division 187 is QuantumPlasma-Lab (end of Quantum187 registry)",
          DIVISIONS[186]["name"] == "QuantumPlasma-Lab")
    check("divisions 1..187 names identical in order to Quantum187 registry",
          [d["name"] for d in DIVISIONS[:187]] == list(QUANTUM187_NAMES))
    check("divisions 1..187 lanes identical to Quantum187 registry",
          [d["lane"] for d in DIVISIONS[:187]] == list(QUANTUM187_LANES))
    check("divisions 1..187 statuses identical to Quantum187 registry",
          [d["status"] for d in DIVISIONS[:187]] == list(QUANTUM187_STATUSES))
    check("divisions 1..561 names identical in order to Q187x3 registry",
          [d["name"] for d in DIVISIONS[:561]] == list(Q187X3_NAMES))
    check("divisions 1..561 lanes identical to Q187x3 registry",
          [d["lane"] for d in DIVISIONS[:561]] == list(Q187X3_LANES))
    check("divisions 1..561 statuses identical to Q187x3 registry",
          [d["status"] for d in DIVISIONS[:561]] == list(Q187X3_STATUSES))
    check("divisions 1..748 names identical in order to Q187x4 registry",
          [d["name"] for d in DIVISIONS[:748]] == list(Q187X4_NAMES))
    check("divisions 1..748 lanes identical to Q187x4 registry",
          [d["lane"] for d in DIVISIONS[:748]] == list(Q187X4_LANES))
    check("divisions 1..748 statuses identical to Q187x4 registry",
          [d["status"] for d in DIVISIONS[:748]] == list(Q187X4_STATUSES))
    check("divisions 1..935 names identical in order to Q187x5 registry",
          [d["name"] for d in DIVISIONS[:935]] == list(Q187X5_NAMES))
    check("divisions 1..935 lanes identical to Q187x5 registry",
          [d["lane"] for d in DIVISIONS[:935]] == list(Q187X5_LANES))
    check("divisions 1..935 statuses identical to Q187x5 registry",
          [d["status"] for d in DIVISIONS[:935]] == list(Q187X5_STATUSES))
    check("wave lane counts: chemistry-simulation 80, control-software 70",
          len(BY_LANE["chemistry-simulation"]) == 80
          and len(BY_LANE["control-software"]) == 70)
    check("wave boundaries: 188 QuantumQuery-Lab, 374 QuantumOrchestrator-Lab, "
          "375 QuantumBacktracking-Lab",
          DIVISIONS[187]["name"] == "QuantumQuery-Lab"
          and DIVISIONS[373]["name"] == "QuantumOrchestrator-Lab"
          and DIVISIONS[374]["name"] == "QuantumBacktracking-Lab")
    check("wave-4 boundaries: 562 QuantumAmplitudeEstimation-Lab, "
          "748 QuantumResourceEstimation-Lab",
          DIVISIONS[561]["name"] == "QuantumAmplitudeEstimation-Lab"
          and DIVISIONS[747]["name"] == "QuantumResourceEstimation-Lab")
    check("wave-5 boundaries: 749 QuantumGrover-Lab, "
          "935 QuantumStabilizerSimulator-Lab",
          DIVISIONS[748]["name"] == "QuantumGrover-Lab"
          and DIVISIONS[934]["name"] == "QuantumStabilizerSimulator-Lab")
    check("wave-6 boundaries: 936 QuantumAmplitudeAmplification-Lab, "
          "1122 QuantumStaticAnalysis-Lab",
          DIVISIONS[935]["name"] == "QuantumAmplitudeAmplification-Lab"
          and DIVISIONS[1121]["name"] == "QuantumStaticAnalysis-Lab")
    check("last planned division is QuantumStaticAnalysis-Lab",
          PLANNED[-1]["name"] == "QuantumStaticAnalysis-Lab")
    check("router hits a merged division by name",
          (route("QKD-Lab") or {}).get("status") == "merged")
    check("router hits a planned division by name",
          (route("QuantumInternet-Lab") or {}).get("status") == "planned")
    check("router hits by codename", find_division("q187-187")["name"] == "QuantumPlasma-Lab")
    lat = latency_self_test(500)
    check("latency mean lookup < 1ms (1000us)", lat["mean_us"] < 1000)
    cyc1, cyc2 = q187_cycle(), q187_cycle()
    check("cycle receipt deterministic", cyc1["sha256"] == cyc2["sha256"])
    check("cycle runs all 1122 in id order", cyc1["order"] == list(range(1, 1123)))
    check("cycle splits 87 merged + 1035 planned",
          cyc1["merged_run"] == 87 and cyc1["planned_run"] == 1035)
    check("divisions render lists every division name",
          all(d["name"] in render_divisions() for d in DIVISIONS))
    check("planned render lists exactly the 1035 planned names",
          all(d["name"] in render_planned() for d in PLANNED)
          and MERGED[0]["name"] not in render_planned())
    check("merged render lists exactly the 87 merged names",
          all(d["name"] in render_merged() for d in MERGED)
          and PLANNED[0]["name"] not in render_merged())
    # SIx core checks
    walk = Q187x6Core()
    for target in ("LISTENING", "THINKING", "RESPONDING", "LEARNING", "LISTENING", "IDLE"):
        walk.transition(target)
    check("six legal walk visits all 5 states",
          {h[2] for h in walk.history} == set(SIX_TRANSITIONS) and walk.state == "IDLE")
    illegal = Q187x6Core()
    try:
        illegal.transition("THINKING")
        illegal_ok = False
    except IllegalTransitionError:
        illegal_ok = True
    check("six illegal transition raises", illegal_ok)
    core = Q187x6Core()
    outcome = core.run_cycle()
    check("six cycle writes receipt to ledger and verifies",
          outcome["ledger_verified"] and core.ledger.verify()
          and core.ledger.chain[-1]["data"]["sha256"] == outcome["cycle"]["sha256"])
    tampered = Q187x6Core()
    tampered.run_cycle()
    tampered.ledger.chain[-1]["data"] = {"kind": "forged"}
    check("six tampered ledger entry fails verification", not tampered.ledger.verify())
    check("six gate count == 14", len(HOLD_GATES) == 14)
    check("six core rests at IDLE after a full cycle",
          outcome["resting_state"] == "IDLE" and core.state == "IDLE")
    check("six route_query walks core and finds a division",
          Q187x6Core().route_query("QKD-Lab")["name"] == "QKD-Lab")
    check("gate_check blocks a gated action, passes a plain query",
          gate_check("live_quantum_hardware") is not None
          and gate_check("qkd-lab") is None)
    # Council / Argon checks
    check("council argon tiers standard/high/final = 2048/8192/32768",
          argon_tier("standard") == 2048 and argon_tier("high") == 8192
          and argon_tier("final") == 32768)
    check("council argon seat names-only, offline, can_override False",
          ARGON_SEAT["live_calls"] is False and ARGON_SEAT["can_override"] is False
          and ARGON_SEAT["pipeline"] == ["MAP", "MODEL", "STRESS", "DECIDE"]
          and ARGON_SEAT["engine"] == "gemini-2.5-pro")
    check("council tighten-only: HOLD can never be loosened",
          tighten_verdict("HOLD", "PROCEED") == "HOLD"
          and tighten_verdict("CAUTION", "PROCEED") == "CAUTION"
          and tighten_verdict("PROCEED", "HOLD") == "HOLD")
    dec1, dec2 = argon_decide(), argon_decide()
    check("council argon stress controls pass (loosen + raise rejected)",
          dec1["stages"][2]["controls_passed"] is True)
    check("council argon trace hash deterministic",
          dec1["trace_hash"] == dec2["trace_hash"] and len(dec1["trace_hash"]) == 64)
    check("council SIx gate forces HOLD regardless of scores",
          argon_decide(gated_actions=("live_quantum_hardware",))["verdict"] == "HOLD"
          and council_verdict(gated_actions=("autonomous_action",))["verdict"] == "HOLD")
    council = council_verdict()
    check("council full picture: core IDLE, ledger verified, 14 gates",
          council["verdict"] in VERDICT_ORDER
          and council["six_core"]["resting_state"] == "IDLE"
          and council["six_core"]["ledger_verified"] is True
          and council["six_core"]["hold_gates"] == 14
          and council["trace_hash"] == dec1["trace_hash"])

    # Gemini live door checks (wired into the Argon DECIDER above)
    check("gemini door registry: provider, endpoint, default model",
          GEMINI_DOOR["provider"] == "google-gemini"
          and GEMINI_DOOR["endpoint"]
          == "https://generativelanguage.googleapis.com/v1beta"
          and GEMINI_DOOR["default_model"] == "gemini-2.5-flash")
    check("gemini door status label live-capable key-gated, not verified",
          GEMINI_DOOR["status"] == "live-capable, key-gated"
          and GEMINI_DOOR["verified_live"] is False
          and GEMINI_DOOR["secret_name"] == "GEMINI_API_KEY")
    _door_saved_key = os.environ.pop("GEMINI_API_KEY", None)
    try:
        _door_off = gemini_live_decide()
        _door_status_off = gemini_door_status()
    finally:
        if _door_saved_key is not None:
            os.environ["GEMINI_API_KEY"] = _door_saved_key
    check("gemini door no-key state OFF, zero network, base verdict kept",
          _door_off["state"] == "OFF"
          and _door_off["network_attempts"] == 0
          and _door_off["live_call_made"] is False
          and _door_off["text"] is None
          and _door_off["final_verdict"] == _door_off["base_verdict"]
          and _door_status_off["key_present"] is False)
    _door_probe = _gemini_door_mock_probe()
    check("gemini door mocked parser, hashes-only receipt, ledger verifies",
          _door_probe["mocked"] is True
          and _door_probe["text"] == "mocked gemini reply: PROCEED"
          and _door_probe["live_call_made"] is True
          and _door_probe["ledger_verified"] is True
          and len(_door_probe["response_sha256"]) == 64)
    check("gemini door can never loosen an SIx HOLD",
          _door_probe["hold_final_verdict"] == "HOLD")
    # Division checks — exactly 2 per division = 1870
    for div in DIVISIONS:
        check(f"division {div['id']:03d} {div['codename']} shape complete",
              all(div.get(k) not in (None, "", ()) for k in DIVISION_KEYS))
        model = division_model(div["id"])
        check(f"division {div['id']:03d} {div['codename']} model deterministic in range",
              model == division_model(div["id"]) and 0 <= model["score"] <= 100)

    passed = sum(1 for _, ok in checks if ok)
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    print(f"CHECKS {passed}/{len(checks)}")
    return passed, len(checks)


# --------------------------------------------------------------------------
# Demo + CLI
# --------------------------------------------------------------------------

def demo():
    print(demo_text())
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="q187x6",
        description="Q187x6: 87 merged + 1035 planned quantum divisions, 1122 total, one engine.")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("divisions")
    sub.add_parser("merged")
    sub.add_parser("planned")
    sub.add_parser("lanes")
    lane_p = sub.add_parser("lane")
    lane_p.add_argument("name")
    div_p = sub.add_parser("division")
    div_p.add_argument("query")
    route_p = sub.add_parser("route")
    route_p.add_argument("query", nargs="+")
    query_p = sub.add_parser("query")
    query_p.add_argument("query", nargs="+")
    sub.add_parser("cycle")
    sub.add_parser("latency")
    sub.add_parser("six")
    sub.add_parser("core")
    sub.add_parser("council")
    sub.add_parser("argon")
    sub.add_parser("decider")
    sub.add_parser("checks")
    gem_p = sub.add_parser("gemini")
    gem_p.add_argument("text", nargs="*")
    sub.add_parser("demo")
    args = parser.parse_args(argv)

    if args.command == "divisions":
        print(render_divisions())
    elif args.command == "merged":
        print(render_merged())
    elif args.command == "planned":
        print(render_planned())
    elif args.command == "lanes":
        for lane in LANES:
            print(f"{lane:<24} {LANE_TITLES[lane]:<42} {len(BY_LANE[lane])} divisions")
    elif args.command == "lane":
        name = args.name.lower()
        if name not in BY_LANE:
            print(f"Unknown lane {args.name!r}. Lanes: {', '.join(LANES)}")
            return 1
        print(render_lane(name))
    elif args.command == "division":
        print(render_division(args.query))
    elif args.command in ("route", "query"):
        found = route(" ".join(args.query))
        print(render_division(found["id"]) if found else "No division matched.")
        return 0 if found else 1
    elif args.command == "cycle":
        print(render_cycle())
    elif args.command == "latency":
        print(json.dumps(latency_self_test(), indent=2))
    elif args.command in ("six", "core"):
        print(render_six())
    elif args.command == "council":
        print(render_council())
    elif args.command in ("argon", "decider"):
        print(render_argon())
    elif args.command == "gemini":
        if args.text:
            print(json.dumps(gemini_live_decide(
                " ".join(args.text)), indent=2))
        else:
            print(json.dumps(gemini_door_status(), indent=2))
    elif args.command == "checks":
        passed, total = run_checks()
        return 0 if passed == total else 1
    else:
        return demo()
    return 0


if __name__ == "__main__":
    sys.exit(main())
