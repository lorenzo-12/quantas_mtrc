/*
Copyright 2024

This file is part of QUANTAS.
QUANTAS is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later
version. QUANTAS is distributed in the hope that it will be useful, but WITHOUT
ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS
FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.
You should have received a copy of the GNU General Public License along with
QUANTAS. If not, see <https://www.gnu.org/licenses/>.
*/

#include <string>
#include <iostream>
#include <fstream>
#include <chrono>
#include "DolevPeer.hpp"
#include "results.hpp"

namespace quantas {

std::string pathToString(const std::unordered_set<interfaceId>& path) {
    std::string result = "{";
    bool first = true;

    for (const auto& id : path) {
        if (!first) {
            result += ", ";
        }
        result += std::to_string(id);
        first = false;
    }

    result += "}";
    return result;
}

static bool registerDolevPeer = []() {
    return PeerRegistry::registerPeerType("DolevPeer", [](interfaceId pubId) {
        return new DolevPeer(new NetworkInterfaceAbstract(pubId));
    });
}();

DolevPeer::DolevPeer(NetworkInterface *networkInterface): Peer(networkInterface) {}

DolevPeer::DolevPeer(const DolevPeer &rhs) : Peer(rhs) {
    msgsSent = rhs.msgsSent;
    changePeerType = rhs.changePeerType;
    ts = rhs.ts;
    tl = rhs.tl;
    sender = rhs.sender;
    receivedMessages = rhs.receivedMessages;
    isByzantine = rhs.isByzantine;
    delivered = rhs.delivered;
    deliveryRound = rhs.deliveryRound;
    mDelivered = rhs.mDelivered;
    allPeers = rhs.allPeers;
}

DolevPeer::~DolevPeer() = default;

void DolevPeer::initParameters(const std::vector<Peer *> &peers, json parameters) {
    ts = parameters.value("ts", 100);
    tl = parameters.value("tl", 100);
    sender = parameters.value("sender", 0);
    vector<int> byzantines = parameters.value("byzantines", vector<int>{});
    if (std::find(byzantines.begin(), byzantines.end(), publicId()) != byzantines.end()) {
        isByzantine = true;
    }
    allPeers = new vector<DolevPeer *>();
    for (Peer* peer : peers) {
        allPeers->push_back(dynamic_cast<DolevPeer*>(peer));
    }

    logFile = parameters.value("logFile", "cout");
}

void DolevPeer::performComputation() {

    if (isByzantine) {
        byzantineBehavior();
    } else {
        correctBehavior();
    }
    
}

void DolevPeer::endOfRound(std::vector<Peer *> &peers) {

    if (publicId() == 0) {
        //cout << "Round " << RoundManager::currentRound() << "  for test - 50_7_" << ts << "_" << tl << endl;
    }
    
    if (RoundManager::currentRound() == RoundManager::lastRound() && publicId() == 0) {
        json results = saveResults(peers);
        LogWriter::pushValue("results", results);
        cout << "[Dolev] finished saving results for test - 100_?_" << ts << "_" << tl << endl;
    }

}

NetworkInterface *DolevPeer::releaseNetworkInterface() {
    NetworkInterface *iface = _networkInterface;
    _networkInterface = nullptr;
    return iface;
}

void DolevPeer::checkInStrm() {

    bool terminate_computation = true;
    int count_delivered = 0;
    int count_total = 0;
    vector<long> byzantine_ids = {};
    if (publicId() == 0) cout << "peer to deliver: " ;
    for (const auto peer : *allPeers) {
        if (peer->isByzantine) {
            byzantine_ids.push_back(peer->publicId());
        }
        if (peer->isByzantine == false && peer->delivered == false){
            terminate_computation = false;
            if (publicId() == 0) cout << peer->publicId() << " ";
        }
        if (peer->isByzantine == false){
            count_total++;
            if (peer->delivered) {
                count_delivered++;
            }
        }
    }
    if (publicId() == 0) cout << endl;

    if (publicId() == 0){
        cout << "Round " << RoundManager::currentRound() << "  for test - 100_?_" << ts << "_" << tl << "  " << count_delivered << "/" << count_total << " - " << logFile <<endl;
        if (terminate_computation) {
            cout << "Terminating computation since all correct peers have delivered the message" << endl;
        }
    }

    if (terminate_computation) {
        return;
    }

    vector<int> toCheck = {};
    while (!inStreamEmpty()) {
        Packet packet = popInStream();
        interfaceId srcId = packet.sourceId();
        json msg = packet.getMessage();

        int m = msg["m"];
        unordered_set<interfaceId> path = msg["path"].get<unordered_set<interfaceId>>();

        // already sent this message, don't process again to avoid cycles
        if (path.find(publicId()) != path.end()) continue; 

        // if already delivered means that I also sent the message (m, {sender})
        // so I can skip processing other messages given that they will have a bigger path than this
        if (delivered) return;

        // if this message is directly from the sender, deliver immediately
        if (packet.sourceId() == sender && path.size() == 0) {
            delivered = true;
            deliveryRound = RoundManager::currentRound();
            mDelivered = m;

            // send this message to allow all nodes to understand I delivered
            // then return
            propagateMsg(m, {sender});
            return;
        }
        
        // not enough neighbors to ever deliver, skip the disjoint check and don't propagate to avoid flooding the network
        if (ts > neighbors().size()){
            cout << "Peer " << publicId() << " has not enough neighbors" << endl;
            continue; 
        }

        path.insert(srcId);
        if (!contained_in(receivedMessages[m], path)) {
            receivedMessages[m].push_back(path);
            propagateMsg(m, path);

            if (find(toCheck.begin(), toCheck.end(), m) == toCheck.end()) {
                toCheck.push_back(m);
            }
        }

    }

    // not enough neighbors to ever deliver, skip the disjoint check to save computation
    if (ts >= neighbors().size()) {
        cout << "Peer " << publicId() << " has not enough neighbors" << endl;
        return;
    }

    // if not enough correct neighbors to ever deliver, skip the disjoint check to save computation
    int byzantine_neighbors = 0;
    for (interfaceId nbr : neighbors()) {
        if (byzantine_ids.end() != find(byzantine_ids.begin(), byzantine_ids.end(), nbr)) {
            byzantine_neighbors++;
        }
    }
    if (neighbors().size() - byzantine_neighbors <= ts) {
        cout << "Peer " << publicId() << " has not enough correct neighbors" << endl;
        return;
    }

    for (const auto& m : toCheck) {
        vector<unordered_set<long>> modified_sets = remove_unnecessary_paths(receivedMessages[m]);
        receivedMessages[m] = modified_sets;
        
        modified_sets = remove_src(receivedMessages[m], 0);
        auto start = chrono::high_resolution_clock::now();
        if (!delivered && k_disjoint(modified_sets, ts+1)) {
            delivered = true;
            deliveryRound = RoundManager::currentRound();
            mDelivered = m;

            // send this message to allow all nodes to understand I delivered
            // then return
            propagateMsg(m, {sender});
            return;
        }
        auto stop = chrono::high_resolution_clock::now();
        auto duration = chrono::duration_cast<chrono::milliseconds>(stop - start);
        //file << duration.count() << " ms\n";

        if (m == 0){
            string filename = "server_output/disjoint_set_" + to_string(publicId()) + ".txt";
            ofstream file(filename, ios::app);
            printAsJson(modified_sets, filename);
            file.close();    
        }
        
    }
}

json DolevPeer::buildMsg(int m, const unordered_set<interfaceId> &path) const {
    json payload;
    payload["m"] = m;
    payload["path"] = path;
    return payload;
}

void DolevPeer::propagateMsg(int m, const unordered_set<interfaceId> &path) {
    for (interfaceId peerId : path) {
        if (peerId == publicId()) {
            // already sent this message, don't propagate again to avoid cycles
            return; 
        }
    }

    json newMsg = buildMsg(m, path);
    broadcast(newMsg);
    //cout << "Round: " << RoundManager::currentRound() << ": - Peer " << publicId() << " ---> " << m << " with path " << pathToString(path) << endl;
    msgsSent += static_cast<int>(neighbors().size());
}


void DolevPeer::correctBehavior() {
    
    // if sender and first round then propagate message 
    if (RoundManager::currentRound() == 1 && publicId() == sender) {
        json payload = buildMsg(0, {});
        broadcast(payload);
        //cout << "Sender " << publicId() << " sent first message" << endl;
        msgsSent += static_cast<int>(neighbors().size());

        delivered = true;
        deliveryRound = RoundManager::currentRound();
        mDelivered = 0;
        //cout << "Sender " << publicId() << " delivered message 0 in round " << deliveryRound << endl;
    }

    // check messages in inStream and propagate if valid
    checkInStrm();
}

void DolevPeer::byzantineBehavior() {
    // Implement byzantine behavior logic here

    // propagate a fake message in the first round
    if (RoundManager::currentRound() == 1) {
        json payload = buildMsg(1, {});
        broadcast(payload);
        //cout << "Byzantine peer " << publicId() << " sent message 1" << endl;
        msgsSent += static_cast<int>(neighbors().size());
    }
    
}

} // namespace quantas
