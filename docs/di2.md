# Di2 feasibility experiment

**Question** — Can this particular 105 Di2 supply useful events to an independent ESP32-S3? Shimano app support alone cannot establish this.

1. Record derailleur model and firmware using E-TUBE PROJECT Cyclist. Note existing assignments. Leave them unchanged. Keep serial numbers private.
2. On a stable trainer or repair stand, use E-TUBE RIDE as a reference. Follow Shimano pairing instructions. Check gear, battery and their update behavior. If shifting, rotate the pedals gently and keep hands clear of the chain.
3. Disconnect the phone app. Test permitted BLE discovery and documented read/notification support on the Feather. Record each capability separately. Avoid concurrent phone connections during baseline testing.
4. Compare 20 deliberate gear changes with a manually recorded sequence. Log missed events, wrong values, update delay and three reconnect attempts. Require 20/20 correct states and no stale gear after disconnect before showing live gear in the prototype.
5. Optional later test — FRONT SHIFT NEXT can free one lever button on supported firmware. Remap only by owner choice. Verify single-press events first. Never assume double or long press support.

| Observation | Decision |
|---|---|
| Gear and battery both verified | Enable independently with validity indicators |
| Button only | Offer page advance and retain local buttons |
| No usable interface | Ship standalone ride metrics and keep Di2 optional |

A BLE connection does not establish ANT support. Do not order an ANT module on speculation. No drivetrain control is in scope.
