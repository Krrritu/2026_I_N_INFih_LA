import json
import xml.etree.ElementTree as ET

from hello_world.formater import (
    plain_text,
    plain_text_upper_case,
    plain_text_lower_case,
    format_to_json,
    format_to_xml,
    get_formatted,
)


def test_plain_text():
    result = plain_text("Hello World!", "Paweł")
    assert result == "Paweł Hello World!"


def test_plain_uppercase():
    result = plain_text_upper_case("Hello World!", "Paweł")
    assert result == "PAWEŁ HELLO WORLD!"


def test_plain_lowercase():
    result = plain_text_lower_case("Hello World!", "Paweł")
    assert result == "paweł hello world!"


def test_format_json():
    result = format_to_json("Hello World!", "Paweł")
    data = json.loads(result)
    assert data == {"imie": "Paweł", "msg": "Hello World!"}


def test_format_xml():
    result = format_to_xml("Hello World!", "Paweł")
    root = ET.fromstring(result)
    assert root.tag == "greetings"
    assert root.findtext("name") == "Paweł"
    assert root.findtext("msg") == "Hello World!"


def test_json_special_characters():
    result = format_to_json('Hello "World"!', "Paweł")
    data = json.loads(result)
    assert data["msg"] == 'Hello "World"!'


def test_xml_special_characters():
    result = format_to_xml("Hello <World>!", "Adam & Ewa")
    root = ET.fromstring(result)
    assert root.findtext("name") == "Adam & Ewa"
    assert root.findtext("msg") == "Hello <World>!"


def test_unknown_format():
    result = get_formatted("Hello World!", "Paweł", "unknown")
    assert result == ""
