"""Run all simulation experiments: blockade, band gap, noise immunity.

    pip install -r requirements.txt
    python run_all.py

Figures -> sim/figures/, data -> sim/results/.
"""
import exp1_blockade
import exp2_band
import exp3_noise
import exp4_mott
import exp5_inband

if __name__ == "__main__":
    print("=== exp1: photon blockade ===")
    exp1_blockade.run()
    print("\n=== exp2: band structure + defect mode ===")
    exp2_band.run()
    print("\n=== exp3: noise immunity ===")
    exp3_noise.run()
    print("\n=== exp4: Mott transition ===")
    exp4_mott.run()
    print("\n=== exp5: in-band channels (D1-D4 mitigations) ===")
    exp5_inband.run()
    print("\nDone. See sim/figures/ and sim/results/")
