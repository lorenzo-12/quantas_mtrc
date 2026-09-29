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
#include "PK_CPAPeer.hpp"
#include "results.hpp"

#include <fstream>
#include <iostream>

namespace quantas {

static bool registerPK_CPAPeer = []() {
    return PeerRegistry::registerPeerType("PK_CPAPeer", [](interfaceId pubId) {
        return new PK_CPAPeer(new NetworkInterfaceAbstract(pubId));
    });
}();

PK_CPAPeer::PK_CPAPeer(NetworkInterface *networkInterface): Peer(networkInterface) {}

PK_CPAPeer::PK_CPAPeer(const PK_CPAPeer &rhs) : Peer(rhs) {
    msgsSent = rhs.msgsSent;
    changePeerType = rhs.changePeerType;
    ts = rhs.ts;
    tl = rhs.tl;
    sender = rhs.sender;
    isByzantine = rhs.isByzantine;
    delivered = rhs.delivered;
    deliveryRound = rhs.deliveryRound;
    mDelivered = rhs.mDelivered;
}

PK_CPAPeer::~PK_CPAPeer() = default;

void PK_CPAPeer::initParameters(const std::vector<Peer *> &peers, json parameters) {
    ts = parameters.value("ts", 100);
    tl = parameters.value("tl", 100);
    sender = parameters.value("sender", 0);
    vector<int> byzantines = parameters.value("byzantines", vector<int>{});
    if (std::find(byzantines.begin(), byzantines.end(), publicId()) != byzantines.end()) {
        isByzantine = true;
    }
}

void PK_CPAPeer::performComputation() {

    if (isByzantine) {
        byzantineBehavior();
    } else {
        correctBehavior();
    }
    
}

void PK_CPAPeer::endOfRound(std::vector<Peer *> &peers) {
    
    if (RoundManager::currentRound() == RoundManager::lastRound() && publicId() == 0) {
        json results = saveResults(peers);
        LogWriter::pushValue("results", results);
        cout << "[CPA] finished saving results for test" << endl;
    }

}

NetworkInterface *PK_CPAPeer::releaseNetworkInterface() {
    NetworkInterface *iface = _networkInterface;
    _networkInterface = nullptr;
    return iface;
}

void PK_CPAPeer::checkInStrm() {
    //std::ofstream out("debug.txt",  std::ios::app);
    while (!inStreamEmpty()) {
        Packet packet = popInStream();
        interfaceId srcId = packet.sourceId();
        json msg = packet.getMessage();

        int m = msg["m"];
        bool b = msg["b"];

        // check if we already delivered than do nothing
        if (delivered) return; 

        // if we receive it directly from the sender or if it is a signed message then we deliver it and propagate it
        if (srcId == sender || b==true) {
            delivered = true;
            deliveryRound = RoundManager::currentRound();
            mDelivered = m;
            
            propagateMsg(m, b);
        }

    }
    //if (delivered) return;
    //out << "Peer " << publicId() << " 0: " << count(receivedMessages, 0) << " - 1: " << count(receivedMessages, 1) << endl;
}

json PK_CPAPeer::buildMsg(int m, bool b) const {
    json payload;
    payload["m"] = m;
    payload["b"] = b;
    return payload;
}

void PK_CPAPeer::propagateMsg(int m, bool b) {
    for (interfaceId peerId : neighbors()) {
        if (peerId == publicId()) continue;
        json newMsg = buildMsg(m, b); 
        unicastTo(newMsg, peerId);
        msgsSent++;
    }
}


void PK_CPAPeer::correctBehavior() {

    //std::ofstream out("debug.txt",  std::ios::app);
    if (publicId() == sender) {
        //out << "ROUND -- " << RoundManager::currentRound() << endl;
    }
    // if sender and first round then propagate message 
    if (RoundManager::currentRound() == 1 && publicId() == sender) {
        propagateMsg(0, true);

        delivered = true;
        deliveryRound = RoundManager::currentRound();
        mDelivered = 0;
    }

    // check messages in inStream and propagate if valid
    checkInStrm();
}

void PK_CPAPeer::byzantineBehavior() {
    // Implement byzantine behavior logic here

    // propagate a fake message in the first round
    if (RoundManager::currentRound() == 1) {
        propagateMsg(1, 0); 
    }
    
}

} // namespace quantas
