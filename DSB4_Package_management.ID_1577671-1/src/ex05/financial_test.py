#!/usr/bin/env python3
import pytest
from financial import parser

@pytest.fixture
def parser_out():
    return parser('MSFT', 'Total Revenue')

def test_name(parser_out):
    assert parser_out[0] == 'Total Revenue'

def test_len(parser_out):
    assert len(parser_out) > 1

def test_tuple(parser_out):
    assert isinstance(parser_out, tuple)

def test_true_values(parser_out):
    for value in parser_out[1:]:
        assert value.replace(',', '').isdigit()

def test_ticker():
    with pytest.raises(Exception):
        parser('XXXX', 'Total Revenue')

def test_field_name():
    with pytest.raises(Exception):
        parser('MSFT', 'XXXX')
