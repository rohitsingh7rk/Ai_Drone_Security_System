"""Hand-annotated outputs for the supplied 34 fictional descriptions only.

No camera feed, identity recognition, external model, or inferred threat is used.
The original simulator's descriptions are the source of these labels.
"""
SOURCE = "demo_fixture_v1"


def obj(kind, subtype, color, identity, activity):
    return dict(object_type=kind, subtype=subtype, color=color,
                identity=identity, activity=activity)


def truck(activity):
    return obj("vehicle", "truck", "blue", "Ford F150", activity)


def sedan(activity):
    return obj("vehicle", "sedan", "white", "unknown", activity)


def van(activity):
    return obj("vehicle", "van", "unknown", "delivery van", activity)


def person(activity, color="unknown", identity="unknown", subtype="unknown"):
    return obj("person", subtype, color, identity, activity)


def jacket(activity):
    return person(activity, "black", "black jacket")


# These annotations correspond to the original supplied synthetic scenarios.
OBJECTS = {
    1: [truck("entering")], 2: [truck("moving")],
    3: [truck("moving")], 4: [truck("parked")],
    5: [person("walking", "white", "white shirt")],
    6: [person("standing", subtype="worker"), person("standing", subtype="worker")],
    7: [sedan("entering")], 8: [sedan("parked")],
    9: [truck("exiting")], 10: [sedan("exiting")],
    11: [person("carrying", subtype="worker")],
    13: [obj("vehicle", "motorcycle", "red", "unknown", "parked")],
    14: [person("walking")],
    16: [van("entering")], 17: [van("unloading")], 18: [van("exiting")],
    19: [truck("entering")], 20: [truck("moving")], 21: [truck("parked")],
    24: [jacket("standing")], 25: [jacket("remaining")],
    26: [jacket("standing")], 27: [jacket("walking")],
    28: [person("entering")], 29: [person("exiting")],
}
HAZARDS = {30: ["smoke"], 31: ["fire", "smoke"], 32: ["smoke"]}
DESCRIPTIONS = {1: 'A blue Ford F150 truck enters the property.', 2: 'The same blue Ford F150 is moving inside.', 3: 'The blue Ford F150 moves towards the garage.', 4: 'The blue Ford F150 is parked.', 5: 'A person wearing a white shirt is walking.', 6: 'Two workers are standing near the warehouse.', 7: 'A white sedan enters the property.', 8: 'The white sedan is parked.', 9: 'The blue Ford F150 exits the property.', 10: 'The white sedan exits the property.', 11: 'A worker is carrying a box.', 12: 'No unusual activity is visible.', 13: 'A red motorcycle is parked.', 14: 'A person is walking towards the warehouse.', 15: 'Normal warehouse operations are visible.', 16: 'A delivery van enters the property.', 17: 'The delivery van is unloading boxes.', 18: 'The delivery van exits the property.', 19: 'The blue Ford F150 enters the property again.', 20: 'The same blue Ford F150 is moving inside.', 21: 'The blue Ford F150 is parked.', 22: 'The parking area is empty.', 23: 'The main gate is closed.', 24: 'An unknown person wearing a black jacket is standing near the gate.', 25: 'The same person in a black jacket remains near the gate.', 26: 'The same person in a black jacket is still standing near the gate.', 27: 'The person in a black jacket walks away.', 28: 'An unknown person enters the restricted zone.', 29: 'The person leaves the restricted zone.', 30: 'Smoke is visible near the warehouse.', 31: 'Fire and smoke are visible near the warehouse.', 32: 'Smoke is still visible near the warehouse.', 33: 'No unusual activity is visible.', 34: 'The drone is returning towards its dock.'}


def fixture_analysis(frame):
    frame_id = frame["frame_id"]
    if DESCRIPTIONS.get(frame_id) != frame.get("description"):
        return {**frame, "objects": [], "hazards": [],
                "analysis_status": "failed", "analysis_source": SOURCE}
    return {**frame, "objects": [dict(o) for o in OBJECTS.get(frame_id, [])],
            "hazards": list(HAZARDS.get(frame_id, [])),
            "analysis_status": "success", "analysis_source": SOURCE}
