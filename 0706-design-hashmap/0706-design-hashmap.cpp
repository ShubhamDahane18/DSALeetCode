class MyHashMap {
public:
    int SIZE = 15000;
    vector<list<pair<int, int>>> mpp;
    MyHashMap() {
        mpp.resize(SIZE);
    }
    
    int hash(int key){
        return key % SIZE;
    }

    void put(int key, int value) {
        int h = hash(key);
        for(auto &x: mpp[h]){
            if(x.first == key){
                x.second = value;
                return;
            }
        }

        mpp[h].push_back({key, value});
    }
    
    int get(int key) {
        int h = hash(key);
        for(auto &x: mpp[h]){
            if(x.first == key){
                return x.second;
            }
        }

        return -1;
    }
    
    void remove(int key) {
        int h = hash(key);
        for(auto it = mpp[h].begin(); it != mpp[h].end(); it++){
            if(it -> first == key){
                mpp[h].erase(it);
                return;
            }
        }
    }
};

/**
 * Your MyHashMap object will be instantiated and called as such:
 * MyHashMap* obj = new MyHashMap();
 * obj->put(key,value);
 * int param_2 = obj->get(key);
 * obj->remove(key);
 */