import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

def generate_ddos_dataset(num_samples=1000):
    np.random.seed(42)

    # Generate features
    source_ips = [f"192.168.1.{i}" for i in range(1, num_samples + 1)]
    dest_ip = "10.0.0.1"
    packet_counts = np.random.randint(50, 1001, num_samples)
    byte_counts = packet_counts * np.random.randint(50, 51, num_samples)
    durations = np.random.uniform(0.5, 7.0, num_samples)
    protocols = np.random.choice(['TCP', 'UDP'], num_samples)

    # Generate labels (0: normal, 1: DDoS attack)
    # DDoS attacks typically have high packet counts and byte counts
    labels = np.where((packet_counts > 400) & (byte_counts > 20000), 1, 0)

    # Create DataFrame
    data = {
        'source_ip': source_ips,
        'dest_ip': [dest_ip] * num_samples,
        'packet_count': packet_counts,
        'byte_count': byte_counts,
        'duration': durations,
        'protocol': protocols,
        'label': labels
    }

    df = pd.DataFrame(data)

    # Encode categorical variables
    le = LabelEncoder()
    df['protocol_encoded'] = le.fit_transform(df['protocol'])

    return df

if __name__ == "__main__":
    dataset = generate_ddos_dataset(1000)
    dataset.to_csv('../data/ddos_dataset.csv', index=False)
    print("Synthetic DDoS dataset generated and saved to data/ddos_dataset.csv")
    print(f"Dataset shape: {dataset.shape}")
    print(dataset.head())
