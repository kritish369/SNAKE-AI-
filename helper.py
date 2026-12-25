import matplotlib
matplotlib.use('Agg')   # draw to a file, never open a window (avoids the pygame/macOS crash)
import matplotlib.pyplot as plt


def plot(scores, mean_scores, path='training.png'):
    plt.clf()
    plt.title('Training...')
    plt.xlabel('Number of Games')
    plt.ylabel('Score')
    plt.plot(scores, label='score')
    plt.plot(mean_scores, label='mean score')
    plt.ylim(bottom=0)
    plt.text(len(scores) - 1, scores[-1], str(scores[-1]))
    plt.text(len(mean_scores) - 1, mean_scores[-1], str(round(mean_scores[-1], 2)))
    plt.legend(loc='upper left')
    plt.savefig(path)