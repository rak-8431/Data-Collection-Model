from torch.utils.data import Dataset

class OpticalDataset(Dataset):
    """
    Intent:
    A PyTorch Dataset wrapper around tokenized encodings,
    enabling easy access to individual samples for model training.
    """
    def __init__(self, encodings):
        """
        Initialize the dataset with a dictionary of tokenized encodings.

        Args:
            encodings (dict): Dictionary containing tokenized inputs,
                              typically includes 'input_ids', 'attention_mask', etc.
        """
        self.encodings = encodings

    def __len__(self):
        """
        Return the total number of samples in the dataset.
        """
        return self.encodings['input_ids'].shape[0]

    def __getitem__(self, idx):
        """
        Retrieve a single sample indexed by idx.

        Args:
            idx (int): Index of the sample to retrieve.

        Returns:
            dict: A dictionary with the same keys as encodings,
                  each containing the tensor slice corresponding to idx.
        """
        return {key: val[idx] for key, val in self.encodings.items()}