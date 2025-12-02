from vehical import vehical_details
def test_vehical_details():
    expected_output = (
        "Vehical Number: KA6332\n"
        "Owner Name: Sam\n"
        "Vehical Type: car\n"
        "Year of manufacture: 2023" 
    )
    assert vehical_details("KA6332","Sam","car","2023") == expected_output