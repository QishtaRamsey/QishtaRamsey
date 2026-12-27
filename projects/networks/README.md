# Industrial automation and network validation

## ABB training cell

I documented an ABB AC500-eCo V3 controller and CP610 operator panel on a shared training network. I compared the expected protocols with a Wireshark capture from a mirrored switch port.

| Evidence | Interpretation |
|---|---|
| ARP and TCP port 11740 observed | Address resolution and traffic consistent with the CODESYS engineering environment |
| No UDP port 24576 or TCP port 502 in the sample | The capture did not demonstrate NetConfig discovery or Modbus TCP activity |
| HMI commands worked while physical buttons failed in a later test | The panel test alone could not validate the physical input path |

For the button issue, the next diagnostic step would be to compare the input indicator, mapped PLC variable and program state during a supervised bench test. The root cause remains unconfirmed.

## Cisco routing and segmentation

In a separate academic project, I connected LANs across a WAN using static routes, configured authenticated console access and tested both ICMP reachability and TCP sessions. A successful ping answered the routing question. Testing a TCP session separately checked whether the application path could establish a connection.

I also evaluated firewall rules in an OT lab. The public summary omits station addresses, access credentials and device configurations.
