#include <iostream>
#include <vector>
#include <string>
#include <map>
#include <algorithm>
#include <numeric>

using namespace std;

vector<int> parent;
vector<int> sz;

int find_set(int v) {
    if (v == parent[v])
        return v;
    return parent[v] = find_set(parent[v]);
}

void unite_sets(int a, int b) {
    a = find_set(a);
    b = find_set(b);
    if (a != b) {
        if (sz[a] < sz[b])
            swap(a, b);
        parent[b] = a;
        sz[a] += sz[b];
    }
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int N, M;
    cin >> N >> M;

    vector<string> grid(N);
    for (int i = 0; i < N; i++) {
        cin >> grid[i];
    }

    int total_cells = N * M;
    parent.resize(total_cells);
    iota(parent.begin(), parent.end(), 0);
    sz.assign(total_cells, 1);

    for (int r = 0; r < N; r++) {
        int start = 0;
        for (int c = 0; c <= M; c++) {
            if (c == M || grid[r][c] == '.') {
                int end = c - 1;
                int left = start, right = end;
                while (left < right) {
                    unite_sets(r * M + left, r * M + right);
                    left++;
                    right--;
                }
                start = c + 1;
            }
        }
    }

    for (int c = 0; c < M; c++) {
        int start = 0;
        for (int r = 0; r <= N; r++) {
            if (r == N || grid[r][c] == '.') {
                int end = r - 1;
                int top = start, bottom = end;
                while (top < bottom) {
                    unite_sets(top * M + c, bottom * M + c);
                    top++;
                    bottom--;
                }
                start = r + 1;
            }
        }
    }

    map<int, vector<int>> components;
    for (int r = 0; r < N; r++) {
        for (int c = 0; c < M; c++) {
            if (grid[r][c] != '.') {
                components[find_set(r * M + c)].push_back(grid[r][c] - '0');
            }
        }
    }

    map<int, int> new_values;
    for (auto& pair : components) {
        sort(pair.second.begin(), pair.second.end());
        new_values[pair.first] = pair.second[(pair.second.size() - 1) / 2];
    }

    for (int r = 0; r < N; r++) {
        for (int c = 0; c < M; c++) {
            if (grid[r][c] == '.') {
                cout << ".";
            } else {
                cout << new_values[find_set(r * M + c)];
            }
        }
        cout << "\n";
    }

    return 0;
}