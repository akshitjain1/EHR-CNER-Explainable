import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import pandas as pd
import config
import logging

logger = logging.getLogger(__name__)

def plot_entity_distribution(entities, save_path=None):
    """
    Visualize distribution of entity types as a bar chart
    Returns: matplotlib figure
    """
    try:
        if not entities:
            logger.warning("No entities to plot")
            return None
        
        labels = [e["label"] for e in entities]
        counter = Counter(labels)
        
        # Sort by count
        sorted_items = sorted(counter.items(), key=lambda x: x[1], reverse=True)
        labels, counts = zip(*sorted_items) if sorted_items else ([], [])
        
        # Create figure
        fig, ax = plt.subplots(figsize=config.FIGURE_SIZE)
        colors = [config.ENTITY_COLORS.get(label, config.ENTITY_COLORS["DEFAULT"]) for label in labels]
        
        bars = ax.bar(range(len(labels)), counts, color=colors, edgecolor='black', linewidth=1.2)
        ax.set_xticks(range(len(labels)))
        ax.set_xticklabels(labels, rotation=45, ha='right')
        ax.set_xlabel("Entity Type", fontsize=12, fontweight='bold')
        ax.set_ylabel("Count", fontsize=12, fontweight='bold')
        ax.set_title("Clinical Entity Type Distribution", fontsize=14, fontweight='bold', pad=20)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}',
                   ha='center', va='bottom', fontweight='bold')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Entity distribution plot saved to {save_path}")
        
        return fig
    
    except Exception as e:
        logger.error(f"Error creating entity distribution plot: {str(e)}")
        return None

def plot_confidence_distribution(entities, save_path=None):
    """
    Plot confidence score distribution as a histogram
    Returns: matplotlib figure
    """
    try:
        if not entities:
            logger.warning("No entities to plot")
            return None
        
        confidences = [e["confidence"] for e in entities]
        
        fig, ax = plt.subplots(figsize=config.FIGURE_SIZE)
        
        n, bins, patches = ax.hist(confidences, bins=20, edgecolor='black', 
                                     color='#4ECDC4', alpha=0.7, linewidth=1.2)
        
        # Color bars by confidence level
        for i, patch in enumerate(patches):
            if bins[i] >= 0.9:
                patch.set_facecolor('#2ECC71')  # Green for high confidence
            elif bins[i] >= 0.75:
                patch.set_facecolor('#F39C12')  # Orange for medium
            else:
                patch.set_facecolor('#E74C3C')  # Red for lower confidence
        
        ax.axvline(config.CONFIDENCE_THRESHOLD, color='red', linestyle='--', 
                   linewidth=2, label=f'Threshold: {config.CONFIDENCE_THRESHOLD}')
        
        ax.set_xlabel("Confidence Score", fontsize=12, fontweight='bold')
        ax.set_ylabel("Frequency", fontsize=12, fontweight='bold')
        ax.set_title("Entity Confidence Score Distribution", fontsize=14, fontweight='bold', pad=20)
        ax.legend()
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        
        # Add statistics
        avg_conf = sum(confidences) / len(confidences)
        ax.text(0.05, 0.95, f'Mean: {avg_conf:.3f}\nCount: {len(confidences)}',
                transform=ax.transAxes, fontsize=10,
                verticalalignment='top', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Confidence distribution plot saved to {save_path}")
        
        return fig
    
    except Exception as e:
        logger.error(f"Error creating confidence distribution plot: {str(e)}")
        return None

def plot_entity_confidence_by_type(entities, save_path=None):
    """
    Create a box plot showing confidence distribution by entity type
    Returns: matplotlib figure
    """
    try:
        if not entities:
            return None
        
        # Prepare data
        df = pd.DataFrame(entities)
        
        fig, ax = plt.subplots(figsize=(12, 6))
        
        # Create box plot
        entity_types = df['label'].unique()
        colors = [config.ENTITY_COLORS.get(et, config.ENTITY_COLORS["DEFAULT"]) for et in entity_types]
        
        bp = ax.boxplot([df[df['label'] == et]['confidence'].values for et in entity_types],
                        labels=entity_types,
                        patch_artist=True,
                        notch=True,
                        showmeans=True)
        
        # Color the boxes
        for patch, color in zip(bp['boxes'], colors):
            patch.set_facecolor(color)
            patch.set_alpha(0.7)
        
        ax.set_xlabel("Entity Type", fontsize=12, fontweight='bold')
        ax.set_ylabel("Confidence Score", fontsize=12, fontweight='bold')
        ax.set_title("Confidence Distribution by Entity Type", fontsize=14, fontweight='bold', pad=20)
        ax.grid(axis='y', alpha=0.3, linestyle='--')
        plt.xticks(rotation=45, ha='right')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            logger.info(f"Entity-confidence plot saved to {save_path}")
        
        return fig
    
    except Exception as e:
        logger.error(f"Error creating entity-confidence plot: {str(e)}")
        return None

def create_metrics_summary(metrics):
    """
    Create a visual summary of evaluation metrics
    Returns: matplotlib figure
    """
    try:
        fig, ax = plt.subplots(figsize=(8, 6))
        
        metric_names = ['Accuracy', 'Precision', 'Recall', 'F1 Score']
        metric_values = [
            metrics.get('accuracy', 0),
            metrics.get('precision', 0),
            metrics.get('recall', 0),
            metrics.get('f1_score', 0)
        ]
        
        colors = ['#3498DB', '#2ECC71', '#F39C12', '#9B59B6']
        bars = ax.barh(metric_names, metric_values, color=colors, edgecolor='black', linewidth=1.5)
        
        ax.set_xlabel("Score", fontsize=12, fontweight='bold')
        ax.set_title("Model Evaluation Metrics", fontsize=14, fontweight='bold', pad=20)
        ax.set_xlim(0, 1)
        ax.grid(axis='x', alpha=0.3, linestyle='--')
        
        # Add value labels
        for i, (bar, value) in enumerate(zip(bars, metric_values)):
            ax.text(value + 0.02, i, f'{value:.3f}', 
                   va='center', fontweight='bold', fontsize=10)
        
        plt.tight_layout()
        return fig
    
    except Exception as e:
        logger.error(f"Error creating metrics summary: {str(e)}")
        return None
