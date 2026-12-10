#include <bits/stdc++.h>
using namespace std;

#define rep(i, n) for (ll i = 0; i < (n); ++i)
#define repp(i, n) for (ll i = 1; i <= (n); ++i)
#define reps(i, m, n) for (ll i = (m); i <= (n); ++i)
typedef long long ll;
//２次元グリッドを90度回転させた関数

vector<string> rotate90(vector<string> a){
    ll h=a.size(),w=a[0].size();
    vector<string> b(w,string(h,'.'));
    rep(i,w){
        rep(j,h){
            b[i][j]=a[h-1-j][i];
        }
    }
    return b;
}

